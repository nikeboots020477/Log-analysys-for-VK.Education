import re
import datetime
from numpy import unique

def parseLine( line, ip_addresses, queries, recieve_time, time_spent ):
    # here we catch lines containing IP's 
    ip_pattern = re.compile(r"Incoming Conn\{.*?\} on (\d{0,3}\.\d{0,3}\.\d{0,3}\.\d*) accepted")
    ip_match = ip_pattern.search(line)
    if ip_match:
        ip_addresses.append(ip_match.group(1))
        return

    # here we catch line containing Query and its time
    gueries_pattern = re.compile(r"\[(\d+\.\d+\.\d+ )(\d+:\d+:\d+)\] INFO: On Conn.* new Query.*?: (.*)")
    query_match = gueries_pattern.search(line)
    if query_match:
        queries.append(query_match.group(3))
        recieve_time.append(query_match.group(1)+query_match.group(2))
        return
    
    # here we catch number of time spent on handling query
    time_pattern = re.compile(r"End Query.*, done, spent \{ (.*?) : .*? queue, .*? work \}")
    time_match = time_pattern.search( line )
    if time_match:
        time_spent.append( time_match.group(1) )
        return
    

def mostPopularQuery( queries ):
    #using hash for all queries
    mem = {}
    for q in queries:
        if q in mem:
            mem[q] += 1
        else:
            mem[q] = 1    

    max_count = 0
    for query, count in mem.items():
        if count > max_count:
            max_count = count
            most_popular_query = query

    return most_popular_query      


def averageWordCount( queries ):
    word_sum = 0
    for q in queries:
        word_sum += len(q.split()) 
    return int(word_sum/len(queries))


def averageTimeSpent( time_spent ):
    time_sum = 0
    fails = 0 
    for t in time_spent:
        try :
            time_sum += float(t) 
        except ValueError:
            fails += 1
    return time_sum / (len(time_spent) - fails) 


def maxTimeSpent( time_spent ):
    max_time = 0
    for t in time_spent:
        try :
            if max_time < float(t):
                max_time = float(t)
        except ValueError:
            pass
    return max_time    

def averageQueriesPerSec( recieve_time ):
    time_beg = datetime.datetime.strptime(recieve_time[0], "%d.%m.%y %H:%M:%S").timestamp()
    time_end = datetime.datetime.strptime(recieve_time[-1], "%d.%m.%y %H:%M:%S").timestamp()

    return len(recieve_time) / (time_end - time_beg) if (time_end - time_beg) > 0 else len(recieve_time)


def main():
    log_file_path = "spcd.txt" 

    ip_addresses = []
    queries = [] 
    recieve_time = [] 
    time_spent = []

    try:
        with open(log_file_path, "r") as f:
            for line in f:
                parseLine(line, ip_addresses, queries, recieve_time, time_spent) #filling lists

    except FileNotFoundError:
        print(f"Ошибка: Файл лога '{log_file_path}' не найден.")

    print( f"Самый популярный запрос: {mostPopularQuery( queries )}" )
    print( f"Среднее количесвто слов в запросе: {averageWordCount( queries )}" )
    print( f"Среднее количесвто времени выполнения запроса: {averageTimeSpent( time_spent )}" )
    print( f"Максимальное время выполнения запроса: {maxTimeSpent( time_spent )}" )
    print( f"Количество запросов в секунду: {averageQueriesPerSec( recieve_time )}" )
    print("\nIP Клиентов:\n")
    for i in unique(ip_addresses) :
        print(i)


if __name__ == "__main__":
    main()