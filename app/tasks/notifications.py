from app.tasks.celery_app import celery_app

@celery_app.task
def notify_task_created(task_id: int, owner_email: str) -> str:
    message = f"Notification: task {task_id} created for {owner_email}"
    print(message)
    return message
