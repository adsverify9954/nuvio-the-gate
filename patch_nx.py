import io

B = r'C:\Users\sgdys\Downloads\Zangetsu-Ecosystem\Zangetsu-Ecosystem\nuvio-app'

# ---------- 1) HomeScreen: chips + filtering ----------
P = B + r'\composeApp\src\commonMain\kotlin\com\nuvio\app\features\home\HomeScreen.kt'
s = io.open(P, encoding='utf-8', newline='').read().replace('\r\n', '\n')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f"count {n} != {count}: {old[:70]!r}"
    s = s.replace(old, new)

    NL = chr(10)
    for imp in ['androidx.compose.foundation.horizontalScroll', 'androidx.compose.foundation.rememberScrollState',
                'androidx.compose.foundation.shape.RoundedCornerShape', 'androidx.compose.ui.draw.clip',
                'androidx.compose.foundation.background', 'androidx.compose.foundation.clickable',
                'androidx.compose.foundation.layout.Row', 'androidx.compose.foundation.layout.size',
                'androidx.compose.ui.text.font.FontWeight', 'androidx.compose.ui.Alignment']:
        if imp not in s:
            s = s.replace('import androidx.compose.foundation.layout.padding' + NL,
                          'import androidx.compose.foundation.layout.padding' + NL + imp + NL, 1)

rep('import androidx.compose.runtime.saveable.rememberSaveableStateHolder\n',
        'import androidx.compose.runtime.saveable.SaveableStateHolder\nimport androidx.compose.runtime.saveable.rememberSaveable\nimport androidx.compose.runtime.saveable.rememberSaveableStateHolder\n')

# state declaration after topTenItems
rep('''    val topTenItems = remember(sectionsMap) {''',
'''    // Nxsha-style category chips: All / Movies / Series / Anime
    var homeChip by rememberSaveable { mutableStateOf("all") }
    val topTenItems = remember(sectionsMap) {''')

# visibleHomeItems after sectionsMap (uses keyedEnabledHomeItems defined later — so define after keyedEnabledHomeItems)
rep('''    val keyedEnabledHomeItems = remember(enabledHomeItems) {
        enabledHomeItems.withDuplicateSafeLazyKeys(HomeCatalogSettingsItem::key)
    }''',
'''    val keyedEnabledHomeItems = remember(enabledHomeItems) {
        enabledHomeItems.withDuplicateSafeLazyKeys(HomeCatalogSettingsItem::key)
    }
    val visibleHomeItems = remember(keyedEnabledHomeItems, sectionsMap, homeChip) {
        if (homeChip == "all") {
            keyedEnabledHomeItems
        } else {
            keyedEnabledHomeItems.filter { item ->
                if (item.isCollection) return@filter false
                val section = sectionsMap[item.key] ?: return@filter false
                val target = section.target as? com.nuvio.app.features.catalog.CatalogTarget.Addon
                    ?: return@filter false
                val cid = target.catalogId.lowercase()
                when (homeChip) {
                    "movies" -> cid == "movies"
                    "series" -> cid == "series" || cid == "tv"
                    "anime" -> cid == "anime"
                    else -> true
                }
            }
        }
    }''')

# hero guard
rep('''            if (showHeroSlot) {
                item(key = "home_hero", contentType = "hero") {''',
'''            if (showHeroSlot && homeChip == "all") {
                item(key = "home_hero", contentType = "hero") {''')

# chips item first (before hero item emission)
rep('''        if (showHeroSlot && homeChip == "all") {
            item(key = "home_hero", contentType = "hero") {''',
'''            item(key = "home_chips", contentType = "chips") {
                HomeChipRow(
                    selected = homeChip,
                    sectionPadding = homeSectionPadding,
                    onSelect = { homeChip = it },
                )
            }

        if (showHeroSlot && homeChip == "all") {
            item(key = "home_hero", contentType = "hero") {''')

# guard CW + top10 in main else-branch (exact block from read)
rep('''                else -> {
                    homeContinueWatchingSections(
                        preferences = continueWatchingPreferences,
                        continueWatchingItems = continueWatchingItems,
                        upcomingItems = upcomingItems,
                        dataSourceKey = effectiveWatchProgressSource,
                        sectionPadding = homeSectionPadding,
                        layout = continueWatchingLayout,
                        continueWatchingListState = continueWatchingListState,
                        upcomingListState = upcomingListState,
                        onItemClick = onContinueWatchingClick,
                        onItemLongPress = onContinueWatchingLongPress,
                        disintegrationRequest = continueWatchingDisintegrationRequest,
                    )

                    if (topTenItems.isNotEmpty()) {''',
'''                else -> {
                    if (homeChip == "all") {
                        homeContinueWatchingSections(
                            preferences = continueWatchingPreferences,
                            continueWatchingItems = continueWatchingItems,
                            upcomingItems = upcomingItems,
                            dataSourceKey = effectiveWatchProgressSource,
                            sectionPadding = homeSectionPadding,
                            layout = continueWatchingLayout,
                            continueWatchingListState = continueWatchingListState,
                            upcomingListState = upcomingListState,
                            onItemClick = onContinueWatchingClick,
                            onItemLongPress = onContinueWatchingLongPress,
                            disintegrationRequest = continueWatchingDisintegrationRequest,
                        )
                    }

                    if (homeChip == "all" && topTenItems.isNotEmpty()) {''')

# rows: use visibleHomeItems
rep('''                    keyedEnabledHomeItems.forEach { keyedSettingsItem ->
                        val settingsItem = keyedSettingsItem.value''',
'''                    visibleHomeItems.forEach { keyedSettingsItem ->
                        val settingsItem = keyedSettingsItem.value''')

# chips composable (append at end of file)
s += '''

@Composable
private fun HomeChipRow(
    selected: String,
    sectionPadding: Dp,
    onSelect: (String) -> Unit,
) {
    val chips = listOf(
        "all" to stringResource(Res.string.home_chip_all),
        "movies" to stringResource(Res.string.home_chip_movies),
        "series" to stringResource(Res.string.home_chip_series),
        "anime" to stringResource(Res.string.home_chip_anime),
    )
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .horizontalScroll(rememberScrollState())
            .padding(horizontal = sectionPadding, vertical = 6.dp),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        chips.forEach { (value, label) ->
            val active = selected == value
            Box(
                modifier = Modifier
                    .clip(RoundedCornerShape(18.dp))
                    .background(if (active) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surface)
                    .clickable { onSelect(value) }
                    .padding(horizontal = 18.dp, vertical = 8.dp),
            ) {
                Text(
                    text = label,
                    style = MaterialTheme.typography.titleSmall,
                    color = if (active) MaterialTheme.colorScheme.onPrimary else MaterialTheme.colorScheme.onBackground,
                    fontWeight = FontWeight.SemiBold,
                )
            }
        }
    }
}
