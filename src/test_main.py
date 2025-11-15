from models.dao.base_dao import BaseDao

from models.dao.issue_report_dao import IssueReportDao
from models.dao.issue_report_status_dao import IssueReportStatusDao

from models.dao.user_dao import UserDao
from models.dao.comment_dao import CommentDao

from models.dao.support_vote_dao import SupportVoteDao
from models.dao.solution_vote_dao import SolutionVoteDao
start = BaseDao()

# IssueReport
test_issue_report = IssueReportDao()

print(test_issue_report.get_detail(1, 4))

for row in test_issue_report.get_all(4):
    print(row)

for row in test_issue_report.get_all_solution_voted_by_current_user(5):
    print(row)

for row in test_issue_report.get_all_support_voted_by_current_user(6):
    print(row)

# User
test_user = UserDao()
print(test_user.get_current_user_data(14)) 
print(test_user.find_user_by_government_id("33998184842"))
print(test_user.find_user_by_national_id("307-35-5940"))

print(test_user.get_current_user_data(51)) 
print(test_user.find_user_by_government_id("12345"))
print(test_user.find_user_by_national_id("32344"))

# Issue Report Statuses
# test_issue_report_status = IssueReportStatusDao()

# Comment
test_comment = CommentDao()
for row in test_comment.get_all_comment_by_current_user(12):
    print(row)

for row in test_comment.get_all_comment_by_issue_report_id(1):
    print(row)

# Support Vote
# test_support_vote = SupportVoteDao()

# Solution Vote
# test_solution_vote = SolutionVoteDao()
