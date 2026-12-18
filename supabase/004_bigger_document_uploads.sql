-- Tutor Veda: migration 004 — allow PDF documents up to 10 MB.
-- (Photos are resized in the browser before upload, so their limit stays small.)
update storage.buckets set file_size_limit = 10485760 where id = 'tutor-docs';
select 'documents limit: ' || (file_size_limit / 1048576) || ' MB' as result
  from storage.buckets where id = 'tutor-docs';
