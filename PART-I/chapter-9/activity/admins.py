from user import User
from admin import Admin, Privileges

admin = Admin('lee', 'lucero', 23, 'tag', Privileges(['can add post', 'can delete post', 'can be user']))
admin.describe_user()
admin.greet_user()
admin.privileges.show_privileges()
