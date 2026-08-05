    from django.shortcuts import render, get_object_or_404
    from django.http import HttpResponse

    def submit(request, course_id):
        return HttpResponse(f"Submit function for course {course_id}")

    def show_exam_result(request, course_id, submission_id):
        return HttpResponse(f"Result for course {course_id}, submission {submission_id}")
