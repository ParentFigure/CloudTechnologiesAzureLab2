import requests
import threading
import time
import sys

address = "https://lab2matv.greenmeadow-8406a5d0.polandcentral.azurecontainerapps.io/api/users"
requests_count = 10
threads = 5

def make_request():
    response = requests.get(address)
    if response.status_code == 200:
        print("Success")
    else:
        print("Error")
        print(response.status_code)

def make_requests(count):
    for i in range(count):
        make_request()


def make_threads(threadCount, requestCount):
    threads=[]
    for i in range(threadCount):
        thread = threading.Thread(target=make_requests, args=[requestCount])
        threads.append(thread)
        thread.start()

    for i in range(threadCount):
        threads[i].join()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        make_threads(int(sys.argv[1]), int(sys.argv[2]))    
    else:    
        make_threads(threads, requests_count)
