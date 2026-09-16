from django.contrib.auth import get_user_model
from django.contrib.auth.signals import user_logged_in, user_logged_out, user_login_failed
from django.db.models.signals import post_delete, post_init, post_migrate, post_save, pre_delete, pre_init, pre_migrate, pre_save
from django.dispatch import Signal, receiver


User = get_user_model()


@receiver(user_logged_in, sender=User)
def login_success(sender, request, user, **kwargs):
    print('Logged-in Signal')
    print('Sender:', sender)
    print('Request:', request)
    print('User:', user)
    print('Kwargs:', kwargs)


@receiver(user_logged_out, sender=User)
def log_out(sender, request, user, **kwargs):
    print('Logged-out Signal')
    print('Sender:', sender)
    print('Request:', request)
    print('User:', user)
    print('Kwargs:', kwargs)


@receiver(user_login_failed)
def login_failed(sender, credentials, request, **kwargs):
    print('Login Failed Signal')
    print('Sender:', sender)
    print('Credentials:', credentials)
    print('Request:', request)
    print('Kwargs:', kwargs)


@receiver(pre_save, sender=User)
def at_beginning_save(sender, instance, **kwargs):
    print('Pre Save Signal')
    print('Sender:', sender)
    print('Instance:', instance)
    print('Kwargs:', kwargs)


@receiver(post_save, sender=User)
def at_ending_save(sender, instance, created, **kwargs):
    print('Post Save Signal')
    print('Created:', created)
    print('Sender:', sender)
    print('Instance:', instance)
    print('Kwargs:', kwargs)


@receiver(pre_delete, sender=User)
def at_beginning_delete(sender, instance, **kwargs):
    print('Pre Delete Signal')
    print('Sender:', sender)
    print('Instance:', instance)
    print('Kwargs:', kwargs)


@receiver(post_delete, sender=User)
def at_ending_delete(sender, instance, **kwargs):
    print('Post Delete Signal')
    print('Sender:', sender)
    print('Instance:', instance)
    print('Kwargs:', kwargs)


@receiver(pre_init, sender=User)
def at_beginning_init(sender, *args, **kwargs):
    print('Pre Init Signal')
    print('Sender:', sender)
    print('Args:', args)
    print('Kwargs:', kwargs)


@receiver(post_init, sender=User)
def at_ending_init(sender, instance, **kwargs):
    print('Post Init Signal')
    print('Sender:', sender)
    print('Instance:', instance)
    print('Kwargs:', kwargs)


notification = Signal()


@receiver(notification)
def show_notification(sender, **kwargs):
    print(sender)
    print(kwargs)
    print('Notification')