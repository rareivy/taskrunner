from taskrunner import TaskRunner
import random


def fetch_data():
    if random.random() < 0.3:
        raise ConnectionError('Network timeout')
    return {'users': 42}


def process_data():
    return 'processed'


def send_report():
    return 'sent'


runner = TaskRunner(retries=2, delay=0.5)
runner.add(fetch_data, name='Fetch data')
runner.add(process_data, name='Process data')
runner.add(send_report, name='Send report')

results = runner.run()
