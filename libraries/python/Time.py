import time
import datetime
import math

#V1.0.0.1
def get_time():
    return time.time()

def get_time_ms():
    return int(time.time() * 1000)

def get_time_ns():
    return int(time.time() * 1e9)

def get_time_us():
    return int(time.time() * 1e6)

def get_time_monotonic():
    return time.monotonic()

def get_time_monotonic_ns():
    return time.monotonic_ns()

def get_time_perf():
    return time.perf_counter()

def get_time_perf_ns():
    return time.perf_counter_ns()

def get_time_process():
    return time.process_time()

def get_time_thread():
    return time.thread_time()

def get_time_iso():
    return datetime.datetime.now().isoformat()

def get_time_iso_utc():
    return datetime.datetime.utcnow().isoformat()

def get_time_rfc3339():
    return datetime.datetime.now().astimezone().isoformat()

def get_time_rfc3339_utc():
    return datetime.datetime.utcnow().replace(tzinfo=datetime.timezone.utc).isoformat()

def get_time_datetime():
    return datetime.datetime.now()

def get_time_datetime_utc():
    return datetime.datetime.utcnow()

def get_time_formatted():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())

def get_time_formatted_ms():
    return time.strftime("%Y-%m-%d %H:%M:%S.%f", time.localtime())[:-3]

def get_time_formatted_us():
    return time.strftime("%Y-%m-%d %H:%M:%S.%f", time.localtime())

def get_time_formatted_ns():
    s = time.strftime("%Y-%m-%d %H:%M:%S.%f", time.localtime())[:-3]
    return s + str(int(time.time() * 1e9) % 1000).zfill(3)

def get_time_utc():
    return time.gmtime()

def get_time_utc_formatted():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())

def get_time_utc_formatted_ms():
    return time.strftime("%Y-%m-%d %H:%M:%S.%f", time.gmtime())[:-3]

def get_time_utc_formatted_us():
    return time.strftime("%Y-%m-%d %H:%M:%S.%f", time.gmtime())

def get_time_utc_formatted_ns():
    s = time.strftime("%Y-%m-%d %H:%M:%S.%f", time.gmtime())[:-3]
    return s + str(int(time.time() * 1e9) % 1000).zfill(3)

def get_time_epoch():
    return int(time.time())

def get_time_epoch_ms():
    return int(time.time() * 1000)

def get_time_epoch_us():
    return int(time.time() * 1e6)

def get_time_epoch_ns():
    return int(time.time() * 1e9)

def get_time_epoch_float():
    return time.time()

def get_time_epoch_utc():
    return int(time.mktime(time.gmtime()))

def get_time_epoch_local():
    return int(time.mktime(time.localtime()))

def get_time_weekday():
    return datetime.datetime.now().weekday()

def get_time_weeknumber():
    return datetime.datetime.now().isocalendar()[1]

def get_time_dayofyear():
    return datetime.datetime.now().timetuple().tm_yday

def get_time_leapyear():
    y = datetime.datetime.now().year
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)

def get_time_start_of_day():
    d = datetime.datetime.now()
    return datetime.datetime(d.year, d.month, d.day)

def get_time_end_of_day():
    d = datetime.datetime.now()
    return datetime.datetime(d.year, d.month, d.day, 23, 59, 59, 999999)

def Get_Uptime():
    if os.name == 'nt':  
        import time
        return time.time() - os.stat('C:\\').st_ctime
    elif os.name == 'posix': 
        with open('/proc/uptime', 'r') as f:
            uptime_seconds = float(f.readline().split()[0])
            return uptime_seconds

def timestamp_to_datetime(ts):
    return datetime.datetime.fromtimestamp(ts)

def timestamp_to_datetime_utc(ts):
    return datetime.datetime.utcfromtimestamp(ts)

def datetime_to_timestamp(dt):
    return int(dt.timestamp())

def datetime_to_timestamp_ms(dt):
    return int(dt.timestamp() * 1000)

def datetime_to_timestamp_us(dt):
    return int(dt.timestamp() * 1e6)

def datetime_to_timestamp_ns(dt):
    return int(dt.timestamp() * 1e9)

def format_to_timestamp(fmt, s):
    return int(time.mktime(datetime.datetime.strptime(s, fmt).timetuple()))

def format_to_timestamp_ms(fmt, s):
    return int(time.mktime(datetime.datetime.strptime(s, fmt).timetuple()) * 1000)

def format_to_timestamp_us(fmt, s):
    return int(time.mktime(datetime.datetime.strptime(s, fmt).timetuple()) * 1e6)

def format_to_timestamp_ns(fmt, s):
    return int(time.mktime(datetime.datetime.strptime(s, fmt).timetuple()) * 1e9)

def timestamp_to_format(ts, fmt):
    return datetime.datetime.fromtimestamp(ts).strftime(fmt)

def timestamp_to_format_utc(ts, fmt):
    return datetime.datetime.utcfromtimestamp(ts).strftime(fmt)

def get_timezone_offset_hours():
    return -time.timezone / 3600

def get_timezone_offset_seconds():
    return -time.timezone

def get_timezone_name():
    return time.tzname[0]

def convert_timezone(ts, hours):
    z = datetime.timezone(datetime.timedelta(hours=hours))
    return datetime.datetime.fromtimestamp(ts, z)

def convert_timezone_formatted(ts, hours, fmt):
    z = datetime.timezone(datetime.timedelta(hours=hours))
    return datetime.datetime.fromtimestamp(ts, z).strftime(fmt)

def now_tz(hours):
    z = datetime.timezone(datetime.timedelta(hours=hours))
    return datetime.datetime.now(z)

def now_tz_formatted(hours, fmt):
    z = datetime.timezone(datetime.timedelta(hours=hours))
    return datetime.datetime.now(z).strftime(fmt)

def get_filetime():
    return int((time.time() + 11644473600) * 10000000)

def get_tai_offset():
    return 37

def get_tai_time():
    return time.time() + 37

def get_unix_micro():
    return int(time.time() * 1_000_000)

def get_unix_milli_float():
    return time.time() * 1000

def get_unix_micro_float():
    return time.time() * 1_000_000

def get_unix_nano_float():
    return time.time() * 1_000_000_000
