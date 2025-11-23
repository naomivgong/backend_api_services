import threading
from pydantic import BaseModel

#important notes regarding threading:
#You need to do self.lock to iterate through the list
#because you can have a thread modifying the list, while you are reading the list
#two threads can read the same list, and when they go to modify you can add an object
# and since the second thread doesnt know it added an object, it may add a duplicate one 
#since it wasn't in its read
#that is why you need to lock the read, so that each thread gets a holistic view of the list
# If both threads decide the user does not exist, they can both add the same user.”
# Exactly right.
# This is the read → decide → write race:
# Thread A reads list → user not found
# Thread B reads list → user not found
# Thread B appends user
# Thread A, unaware, also appends user
# → duplicate user entries

class UserList(BaseModel):
    user_actions : list[int]

class User:
    def __init__(self, user_id : int):
        self.user_id  = user_id
        self.api_calls = 0
        self.lock = threading.Lock()

# {
#.  camera_id : [list],
#
#
#
# }

class UserManager:
    def __init__(self):
        self.users = [] # {"user_id" : user_id, "user_details" : User_Object}
        self.lock = threading.Lock()

    def record_user_call(self, user_id : int):
        with self.lock:
            found_user = False
            for user_map in self.users:
                cur_id = user_map["user_id"]
                if cur_id == user_id:
                    #python guarantees that vars assigned in side loops/if is still accessible in funciton scope
                    user_object = user_map["user_details"]
                    found_user = True
                    break
            if not found_user:
                user_object = User(user_id)
                self.users.append({"user_id" : user_id, "user_details" : user_object})

        with user_object.lock:
            user_object.api_calls += 1
            return user_object.api_calls
    
    def user_count(self, user_id : int):
        with self.lock:
            for user_map in self.users:
                cur_id = user_map["user_id"]
                if cur_id == user_id:
                    user = user_map["user_details"]
                    return user.api_calls
                
            return 0

    def reset(self, user_id : int):
        with self.lock:
            user = None
            for user_map in self.users:
                cur_id = user_map["user_id"]
                if cur_id == user_id:
                    user = user_map["user_details"]
                    break

        if user is None:
            return {"message": "none found"}
        with user.lock:
            user.api_calls = 0
            return {"message" : "user successfully reset"}
        return {"message" : "user not found"}
    
    
    def bulk_record(self, user_id_list):
        updated_dict = {}
        threads = []
        dict_lock = threading.Lock()
        def helper(user_id):
            updated_calls = self.record_user_call(user_id)
            #you need a lock here,so you do not have multiple threads updating this at once
            with dict_lock:
                updated_dict[user_id] = updated_calls

        for user_id in user_id_list:
            user_id_thread = threading.Thread(target=helper, args=(user_id,))
            threads.append(user_id_thread)
            user_id_thread.start()

        for t in threads:
            t.join()

        return updated_dict

        



            
        





    
