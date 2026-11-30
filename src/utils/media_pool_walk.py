"""Lazy traversal shared by the compound and granular servers."""


def iter_all_media_pool_clips(media_pool):
    """Yield every clip in the media pool, walking subfolders lazily.

    Unlike get_all_media_pool_clips(), this does not materialize the whole tree.
    A caller that breaks early (e.g. find-by-name) stops the walk as soon as it
    has a match, avoiding a full traversal. Each folder access is a Resolve
    bridge round-trip, so early exit is a real win on large projects.

    Yields in the same pre-order (parent clips before descendants, siblings in
    listed order) as the eager get_all_media_pool_clips().
    """
    root_folder = media_pool.GetRootFolder()
    if not root_folder:
        return
    stack = [root_folder]
    while stack:
        folder = stack.pop()
        folder_clips = folder.GetClipList()
        if folder_clips:
            for clip in folder_clips:
                yield clip
        sub_folders = folder.GetSubFolderList()
        if sub_folders:
            # Reversed so the LIFO stack pops siblings in their listed order.
            stack.extend(reversed(list(sub_folders)))
