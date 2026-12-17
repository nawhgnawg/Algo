class user:
  def __init__(self, id='codetree', lv='10'):
    self.id = id
    self.lv = lv


user2_id, user2_level = input().split()
user2_level = int(user2_level)

user1 = user()
user2 = user(user2_id, user2_level)

print(f'user {user1.id} lv {user1.lv}')
print(f'user {user2.id} lv {user2.lv}')

