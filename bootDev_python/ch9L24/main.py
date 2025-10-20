def filter_messages(messages):
    filtered_messages=[]
    dang_counts=[]
    for message in messages:
        words=message.split()
        good_words=[]
        bad_words=[]
        for word in words:
            if word=="dang":
                bad_words.append(word)
            else:
                good_words.append(word)
        filtered_message=" ".join(good_words)
        filtered_messages.append(filtered_message)

        dang_count=len(bad_words)
        dang_counts.append(dang_count)
    return filtered_messages,dang_counts
def main():
    messages = [
        "beyene is a dang good student",
        "this dang message has a dang word",
        "no dang here at all"
    ]
    
    result = filter_messages(messages)
    print("\nFinal Result:")
    print("Filtered Messages:", result[0])
    print("Dang Counts:", result[1])
    return result


if __name__ == "__main__":
    main()