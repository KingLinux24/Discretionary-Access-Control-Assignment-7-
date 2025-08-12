class AccessNode:
    def __init__(self, subject, obj, rights):
        self.subject = subject
        self.obj = obj
        self.rights = set(rights)
        self.next = None

class AccessControlList:
    def __init__(self):
        self.head = None

    def grant(self, subject, obj, rights):
        # Check if entry exists
        current = self.head
        while current:
            if current.subject == subject and current.obj == obj:
                current.rights.update(rights)
                print(f"Updated rights for ({subject}, {obj}): {current.rights}")
                return
            current = current.next
        # If not found, create new node
        new_node = AccessNode(subject, obj, rights)
        new_node.next = self.head
        self.head = new_node
        print(f"Granted rights for ({subject}, {obj}): {rights}")

    def revoke(self, subject, obj, rights):
        current = self.head
        while current:
            if current.subject == subject and current.obj == obj:
                current.rights.difference_update(rights)
                print(f"Revoked rights for ({subject}, {obj}): {rights}")
                if not current.rights:
                    # Remove node if no rights left
                    self._remove_node(subject, obj)
                return
            current = current.next
        print(f"No matching entry found to revoke for ({subject}, {obj})")

    def _remove_node(self, subject, obj):
        prev = None
        current = self.head
        while current:
            if current.subject == subject and current.obj == obj:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                print(f"Removed access entry for ({subject}, {obj}) as no rights remain")
                return
            prev = current
            current = current.next

    def check_access(self, subject, obj, right):
        current = self.head
        while current:
            if current.subject == subject and current.obj == obj:
                if right in current.rights:
                    print(f"Access GRANTED for {subject} on {obj} with right {right}")
                    return True
                else:
                    print(f"Access DENIED for {subject} on {obj} with right {right}")
                    return False
            current = current.next
        print(f"Access DENIED for {subject} on {obj} with right {right} (no entry found)")
        return False

    def display(self):
        print("Current Access Control List:")
        current = self.head
        if not current:
            print("  No access policies defined.")
            return
        while current:
            print(f"  Subject: {current.subject}, Object: {current.obj}, Rights: {', '.join(current.rights)}")
            current = current.next

def main():
    acl = AccessControlList()
    valid_rights = {"Read", "Write", "Own", "Execute", "Run", "Open", "Stop", "Search", "Access"}
    print("Discretionary Access Control System")
    print("Subjects: S1, S2, ..., Sn")
    print("Objects: File (F1, F2), Process (P1, P2), Directory (D1, D2), Database (DB1, DB2), Device (DiskDriver, Printer, I/O)")
    print("Rights: Read, Write, Own, Execute, Run, Open, Stop, Search, Access")
    print("Commands:")
    print("  GRANT Subject Object Rights(comma separated)")
    print("  REVOKE Subject Object Rights(comma separated)")
    print("  CHECK Subject Object Right")
    print("  DISPLAY")
    print("  EXIT")

    while True:
        command = input("Enter command: ").strip()
        if not command:
            continue
        parts = command.split()
        if len(parts) == 0:
            continue
        cmd = parts[0].upper()

        if cmd == "EXIT":
            print("Exiting DAC system.")
            break
        elif cmd == "DISPLAY":
            acl.display()
        elif cmd == "GRANT":
            if len(parts) < 4:
                print("Invalid GRANT command. Usage: GRANT Subject Object Rights(comma separated)")
                continue
            subject = parts[1]
            obj = parts[2]
            rights = set(r.strip().capitalize() for r in " ".join(parts[3:]).split(","))
            invalid = rights - valid_rights
            if invalid:
                print(f"Invalid rights specified: {', '.join(invalid)}")
                continue
            acl.grant(subject, obj, rights)
        elif cmd == "REVOKE":
            if len(parts) < 4:
                print("Invalid REVOKE command. Usage: REVOKE Subject Object Rights(comma separated)")
                continue
            subject = parts[1]
            obj = parts[2]
            rights = set(r.strip().capitalize() for r in " ".join(parts[3:]).split(","))
            invalid = rights - valid_rights
            if invalid:
                print(f"Invalid rights specified: {', '.join(invalid)}")
                continue
            acl.revoke(subject, obj, rights)
        elif cmd == "CHECK":
            if len(parts) != 4:
                print("Invalid CHECK command. Usage: CHECK Subject Object Right")
                continue
            subject = parts[1]
            obj = parts[2]
            right = parts[3].capitalize()
            if right not in valid_rights:
                print(f"Invalid right specified: {right}")
                continue
            acl.check_access(subject, obj, right)
        else:
            print("Unknown command. Valid commands are: GRANT, REVOKE, CHECK, DISPLAY, EXIT")

if __name__ == "__main__":
    main()
