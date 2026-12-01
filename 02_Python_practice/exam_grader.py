apply_grace = lambda score, grace =5: score+grace
print(apply_grace(55))

def final_exam_report(student_name,*raw_scores):
	total = 0
	for i in raw_scores:
		total=total+apply_grace(i)
	average = round(total/len(raw_scores),2)
	return student_name,average
name,average_score = final_exam_report("Samyu", 95,78,93,88,91)
print(f"Dear {name} your average score is {average_score}")
		