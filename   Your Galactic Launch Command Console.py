import random
import heapq

def quicksort_destinations(arr, start = 0, end = None):
    if end == None:
        end = len(arr) - 1
    if start < end:
        x = partition(arr, start, end)
        quicksort_destinations(arr, start, x - 1)
        quicksort_destinations(arr, x + 1, end)

def partition(arr, start, end):
    pivot = random.randint(start, end)
    arr[pivot], arr[end] = arr[end], arr[pivot]
    i = start - 1
    for j in range(start, end):
        if arr[j].lower() < arr[end].lower():
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[end] = arr[end], arr[i + 1]
    return i + 1

class launchpad_queue:
    def __init__(self, payloads):
        self.payloads = payloads
        heapq.heapify(self.payloads)

    def add(self, payload):
        heapq.heappush(self.payloads, payload)

    def remove(self):
        heapq.heappop(self.payloads)

    def get_payloads(self):
        return self.payloads

class Starport:
    def __init__(self, name, coordinates, fuel_capacity):
        self.name = name
        self.coordinates = coordinates
        self.fuel_capacity = fuel_capacity
        self.connections = []

    def connectivity_score_check(self):
        return len(self.connections)

def are_connected(portA, portB, galactic_map = None):
    if galactic_map == None:
        return portA in portB.connections and portB in portA.connections
    return portA in galactic_map[portB] and portB in galactic_map[portA]
