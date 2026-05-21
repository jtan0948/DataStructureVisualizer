class BinarySearch:
    def __init__(self, data):
        self.data = data

    def search_steps(self, target):
        left = 0
        right = len(self.data) - 1

        while left <= right:
            mid = (left + right) // 2

            if self.data[mid] == target:
                yield {
                    "left": left,
                    "right": right,
                    "mid": mid,
                    "found": mid,
                    "message": f"Found {target} at index {mid}."
                }
                return

            elif self.data[mid] < target:
                yield {
                    "left": left,
                    "right": right,
                    "mid": mid,
                    "found": None,
                    "message": f"{self.data[mid]} is smaller than {target}, so move Left to mid + 1."
                }

                left = mid + 1

            else:
                yield {
                    "left": left,
                    "right": right,
                    "mid": mid,
                    "found": None,
                    "message": f"{self.data[mid]} is larger than {target}, so move Right to mid - 1."
                }

                right = mid - 1

        yield {
            "left": None,
            "right": None,
            "mid": None,
            "found": None,
            "message": f"{target} was not found."
        }