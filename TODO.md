# TODO: Convert FBVs to CBVs in itian app

## Approved Plan Steps (to track progress):

- [x] Step 1: Edit itian/views.py - Add CBV imports, define TraineeListView and TraineeCreateView classes, remove old trainee_list() and trainee_add() functions.
- [x] Step 2: Edit itian/urls.py - Update trainee_list and trainee_add paths to use .as_view().
- [x] Step 3: Verify changes with python manage.py runserver (optional test).
- [x] Step 4: Mark complete and use attempt_completion.

Updated as steps complete.

