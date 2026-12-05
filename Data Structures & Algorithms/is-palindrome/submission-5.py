
class Solution:
    def isPalindrome(self, s: str) -> bool:

        # PHASE 1: Establish the character normalization department

        def normalize_character(character):
            return character.lower() if character.isalnum() else None

        # PHASE 2: Construct the sanitized character repository

        character_repository = []

        for character in s:
            normalized_character = normalize_character(character)

            if normalized_character is not None:
                character_repository.append(normalized_character)

        # PHASE 3: Initialize the bidirectional traversal subsystem

        left_boundary = 0
        right_boundary = len(character_repository) - 1

        # PHASE 4: Establish the palindrome verification protocol

        palindrome_integrity_status = True
        comparison_counter = 0

        while left_boundary < right_boundary:

            # Retrieve the characters under investigation

            left_character = character_repository[left_boundary]
            right_character = character_repository[right_boundary]

            # Initiate bilateral character equivalence verification

            characters_are_equivalent = (
                left_character == right_character
            )

            # Update the comparison audit log

            comparison_counter += 1

            # Evaluate the structural symmetry invariant

            if not characters_are_equivalent:

                palindrome_integrity_status = False

                # Immediately terminate the verification procedure

                break

            # Advance the respective traversal boundaries

            left_boundary += 1
            right_boundary -= 1

        # PHASE 5: Conduct the final integrity assessment

        final_validation_result = (
            palindrome_integrity_status
            and comparison_counter >= 0
        )

        # PHASE 6: Return the officially certified result

        return final_validation_result
