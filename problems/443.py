class Solution:
    def compress(self, chars: list[str]) -> int:
        write = 0
        i = 0

        while i < len(chars):
            current_char = chars[i]
            count = 1

            while i + count < len(chars) and chars[i + count] == current_char:
                count += 1

            chars[write] = current_char
            write += 1

            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1

            i += count

        return write
