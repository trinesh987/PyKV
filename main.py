import os
class PyKV:
    """
    A persistent Key-Value store based on Log-Structured architecture.
    Features:
    - In-Memory Caching (Fast Reads)
    - Append-Only Logging (Fast Writes)
    - Crash Recovery
    - Compaction (Garbage Collection)
    """
    def __init__(self,filename):
        self.filename = filename
        self.cache = {}
        
        if os.path.exists(self.filename):
            self._load_from_disk()

    def __getitem__(self,key):
        if key not in self.cache:
            raise KeyError(key)
        return self.cache[key]
    def __setitem__(self,key,value):
        self.cache[key] = value
        return self._persist(key, value)
    def _persist(self,key,value):
        str_format = f"{key},{value}\n"
        with open(self.filename,"a") as log_file:
            log_file.write(str_format)
    def _load_from_disk(self):
        if not os.path.exists(self.filename):
            return 
        with open(self.filename,'r') as update_file:
            for i in update_file:
                res = i.strip()
                if not res:
                    continue
                k,v = res.split(',',1)
                self.cache[k] = v
    def compact(self):
        file_name = self.filename + ".tmp"
        with open(file_name,'w') as temp_file:
            for k, v in self.cache.items():
                line = f"{k},{v}\n"
                temp_file.write(line)

        if os.path.exists(self.filename):
            os.remove(self.filename)
        os.rename(file_name,self.filename)
        
# --- Usage Example ---
if __name__ == "__main__":
    db = PyKV("mydb.data")

    db["user_id"] = "12345"
    db["status"] = "active"
    
    print(f"Current User:{db['user_id']}")
    db.compact()