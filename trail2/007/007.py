class RendezvousInfo:

  def __init__(self, code: str, place: str, time: str):
    self.code = code
    self.place = place
    self.time = time


code, place, time = input().split()
info = RendezvousInfo(code, place, time)

print(f"secret code : {info.code}")
print(f"meeting point : {info.place}")
print(f"time : {info.time}")