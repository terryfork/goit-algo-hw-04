def merge_k_lists(lists):
    sorted_list = []
    while True:
        row = [l[0] for l in lists if l]
        if not row:
            return sorted_list
        minim = min(row)
        for l in lists:
            if l and l[0] == minim:
                sorted_list.append(l.pop(0))
        

def main():
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print("Відсортований список:", merged_list)


if __name__ == "__main__":
    main()
