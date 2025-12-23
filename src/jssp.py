import os

class JSSP:
    def __init__(self, file_path):
        self.num_jobs = 0
        self.num_machines = 0
        self.jobs_data = []
        self.load_data(file_path)

    def load_data(self, file_path):
        with open(file_path, 'r') as f:
            lines = f.readlines()
            
        data_lines = []
        for line in lines:
            line = line.strip()
            if not line or any(c.isalpha() for c in line[:3]):
                continue
            data_lines.append(line)

        if not data_lines:
            raise ValueError("Invalid")

        self.num_jobs, self.num_machines = map(int, data_lines[0].split())

        for line in data_lines[1:]:
            parts = list(map(int, line.split()))
            job = [(parts[i], parts[i+1]) for i in range(0, len(parts), 2)]
            self.jobs_data.append(job)

    def calculate_makespan(self, chromosome):
        machine_free_time = [0] * self.num_machines
        job_next_op_time = [0] * self.num_jobs
        job_op_index = [0] * self.num_jobs

        for job_id in chromosome:
            op_idx = job_op_index[job_id]
            machine_id, duration = self.jobs_data[job_id][op_idx]

            start_time = max(machine_free_time[machine_id], job_next_op_time[job_id])
            end_time = start_time + duration

            machine_free_time[machine_id] = end_time
            job_next_op_time[job_id] = end_time
            job_op_index[job_id] += 1

        return max(machine_free_time)

if __name__ == "__main__":
    problem = JSSP("../data/la01.txt")
    print(f"Jobs: {problem.num_jobs}, Machines: {problem.num_machines}")
    test_chromosome = [i for i in range(problem.num_jobs)] * problem.num_machines
    print(f"Test Makespan: {problem.calculate_makespan(test_chromosome)}")