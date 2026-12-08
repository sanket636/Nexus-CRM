from .models import Notification


def create_notification(
    recipient,
    title,
    message,
    notification_type='INFO',
    related_url=None
):
    """
    Create a notification for a specific user.
    """

    if not recipient:
        return None

    notification = Notification.objects.create(
        recipient=recipient,
        title=title,
        message=message,
        notification_type=notification_type,
        related_url=related_url
    )

    return notification