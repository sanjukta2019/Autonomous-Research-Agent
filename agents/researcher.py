from agents.planner import plan_research
from tools.research_sources import research_sources
from agents.research_analyzer import analyze_research


def conduct_research(
    topic: str,
    max_tasks: int = 5,
    max_results_per_task: int = 5
) -> dict:
    """
    Coordinate the autonomous research workflow.

    Steps:
        1. Generate a research plan.
        2. Execute each research task.
        3. Collect sources using Tavily and Web Reader.
        4. Analyze all collected sources using Gemini.
        5. Return the complete research results.
    """

    if not isinstance(topic, str) or not topic.strip():
        raise ValueError("Research topic cannot be empty.")

    if not isinstance(max_tasks, int) or isinstance(max_tasks, bool):
        raise ValueError("max_tasks must be an integer.")

    if not 1 <= max_tasks <= 10:
        raise ValueError("max_tasks must be between 1 and 10.")

    if (
        not isinstance(max_results_per_task, int)
        or isinstance(max_results_per_task, bool)
        or max_results_per_task < 1
    ):
        raise ValueError(
            "max_results_per_task must be a positive integer."
        )

    topic = topic.strip()

    print("\n========== AUTONOMOUS RESEARCH ==========")
    print("Research topic:", topic)

    # STEP 1: Generate research plan.
    print("\n[STEP 1] Generating research plan...")

    planning_result = plan_research(
        topic=topic,
        max_tasks=max_tasks
    )

    if not planning_result["success"]:
        return {
            "success": False,
            "topic": topic,
            "plan": None,
            "task_results": [],
            "sources": [],
            "analysis": None,
            "error": planning_result["error"]
        }

    plan = planning_result["plan"]
    tasks = plan["research_tasks"]

    print("Research plan generated successfully.")
    print("Total research tasks:", len(tasks))

    # STEP 2: Execute research tasks.
    all_sources = []
    task_results = []

    for index, task in enumerate(tasks, start=1):

        task_id = task["task_id"]
        search_query = task["search_query"]

        print(f"\n[STEP 2] Executing task {index}/{len(tasks)}")
        print("Task ID:", task_id)
        print("Research question:", task["question"])
        print("Search query:", search_query)

        try:
            sources = research_sources(
                query=search_query,
                max_results=max_results_per_task
            )

            # Attach task information to each source.
            for source in sources:
                source["research_task_id"] = task_id
                source["research_question"] = task["question"]

            all_sources.extend(sources)

            task_results.append({
                "task_id": task_id,
                "question": task["question"],
                "success": bool(sources),
                "source_count": len(sources),
                "error": None if sources else "No sources found."
            })

            print("Sources collected:", len(sources))

        except Exception as error:

            task_results.append({
                "task_id": task_id,
                "question": task["question"],
                "success": False,
                "source_count": 0,
                "error": str(error)
            })

            print("Task failed:", str(error))

    # STEP 3: Check collected research sources.
    print("\n[STEP 3] Research collection completed.")
    print("Total sources collected:", len(all_sources))

    if not all_sources:
        return {
            "success": False,
            "topic": topic,
            "plan": plan,
            "task_results": task_results,
            "sources": [],
            "analysis": None,
            "error": "No research sources were collected."
        }

    # STEP 4: Analyze collected research using Gemini.
    print("\n[STEP 4] Analyzing research using Gemini...")

    analysis_result = analyze_research(
        topic=topic,
        sources=all_sources
    )

    if not analysis_result["success"]:
        return {
            "success": False,
            "topic": topic,
            "plan": plan,
            "task_results": task_results,
            "sources": all_sources,
            "analysis": None,
            "error": analysis_result["error"]
        }

    print("Research analysis completed successfully.")

    # STEP 5: Return complete research results.
    failed_tasks = sum(
        1 for result in task_results
        if not result["success"]
    )

    return {
        "success": True,
        "topic": topic,
        "model": analysis_result["model"],
        "plan": plan,
        "task_count": len(tasks),
        "completed_tasks": len(tasks) - failed_tasks,
        "failed_tasks": failed_tasks,
        "source_count": len(all_sources),
        "task_results": task_results,
        "sources": all_sources,
        "analysis": analysis_result["analysis"],
        "error": None
    }


if __name__ == "__main__":

    research_topic = (
        "Benefits and risks of AI agents in business"
    )

    result = conduct_research(
        topic=research_topic,
        max_tasks=3,
        max_results_per_task=3
    )

    print("\n========== RESEARCH SUMMARY ==========")
    print("Success:", result["success"])
    print("Topic:", result["topic"])

    if result["success"]:

        print("Total tasks:", result["task_count"])
        print("Completed tasks:", result["completed_tasks"])
        print("Failed tasks:", result["failed_tasks"])
        print("Total sources:", result["source_count"])

        print("\n========== RESEARCH ANALYSIS ==========")
        print(result["analysis"])

    else:
        print("Error:", result["error"])
