
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        count1 = {}
        count2 = {}

        # Count characters in s1
        for c in s1:
            count1[c] = count1.get(c, 0) + 1

        # Build the first window in s2
        for i in range(len(s1)):
            c = s2[i]
            count2[c] = count2.get(c, 0) + 1

        # Check the first window
        if count1 == count2:
            return True

        # Slide the window
        l = 0

        for r in range(len(s1), len(s2)):
            # Add the new character on the right
            new_char = s2[r]
            count2[new_char] = count2.get(new_char, 0) + 1

            # Remove the old character on the left
            old_char = s2[l]
            count2[old_char] -= 1

            # Remove keys with zero frequency
            if count2[old_char] == 0:
                del count2[old_char]

            l += 1

            # Compare character frequencies
            if count1 == count2:
                return True

        return False
