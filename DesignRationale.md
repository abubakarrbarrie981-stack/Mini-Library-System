# Design Rationale

This Library System uses three data structures: dictionary, list, and tuple.

1. Dictionary for Books:
Each book is stored under a unique ISBN key. Dictionaries provide fast lookup and update, making them ideal for managing unique objects.

2. List of Dictionaries for Members:
Members do not have a natural primary key suitable for dictionary indexing. Therefore, a list stores multiple member records, where each record is a dictionary containing member details.

3. Tuple for Genres:
Genres are predefined and should not change during execution. Since tuples are immutable, they are the best choice for fixed data.

This structure ensures efficiency, organization, and clarity in the system’s operations.
