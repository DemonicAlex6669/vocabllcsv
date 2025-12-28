import re
import io

def main():
    content = None

    with io.open("n5vocab.txt", "r", encoding="utf-8") as f:
        content = f.read()
    if content is not None:
        #sort content into catagories for csv
        for line in content.splitlines():
            words = ["verb", "adjective", "noun"]
            number = ""
            japanese = ""
            vtype = ""
            english = ""
            spoken = ""
            if "#" in line:
                continue
            parts = re.split(r"\s{2,}", line)
            count = 5
            if len(parts) == 4:
                number, japanese, vtype, english = parts
                count = 4
            elif len(parts) == 5:
                number, japanese, spoken, vtype, english = parts
                count = 5
            elif len(parts) == 1:
                part = parts[0]
                if len(part) <= 5 and not any(word in part for word in words):
                    if count == 4:
                        spoken = part
            elif len(parts) == 2:
                a, b = parts
                if len(a) <= 5 and not any(word in a for word in words):
                    spoken = a
                    if not any(word in b for word in words):
                        vtype = b
                    else:
                        english = english + b
                elif not any(word in a for word in words):
                    vtype = a
                    english = english + b
            elif len(parts) == 3:
                a, b, c = parts
                spoken = a
                vtype = vtype + b
                english = english + c
            else:
                print("there was a problem with the contents of this line /n", line)
            with io.open("vocab.csv", "a", encoding="utf-8") as f:
                english = unicode(english, "utf-8")
                japanese = unicode(japanese, "utf-8")
                spoken = unicode(spoken, "utf-8")
                f.write("vocab,,Vocab, {},,{}, {},".format(english, japanese, spoken))
                #f.write(f"vocab,,Vocab, {english},,{japanese}, {spoken},") 
                #fix f type, can't use f type because python 2
if __name__ == "__main__":
    main()
