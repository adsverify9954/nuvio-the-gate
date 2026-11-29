import io

B = r'C:\Users\sgdys\Downloads\Zangetsu-Ecosystem\Zangetsu-Ecosystem\nuvio-app'
NL = chr(10)

# ================= 1) HomeScreen: chips + filtering =================
P = B + r'\composeApp\src\commonMain\kotlin\com\nuvio\app\features\home\HomeScreen.kt'
s = io.open(P, encoding='utf-8', newline='').read().replace('\r\n', '\n')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f"count {n} != {count}: {old[:70]!r}"
    s = s.replace(old, new)

if 'import androidx.compose.runtime.saveable.rememberSaveable' + NL not in s:
    s = s.replace('import androidx.compose.runtime.Composable' + NL,
                  'import androidx.compose.runtime.Composable' + NL +
                  'import androidx.compose.runtime.saveable.rememberSaveable' + NL, 1)

imp_adds = [
    'androidx.compose.foundation.horizontalScroll',
    'androidx.compose.foundation.rememberScrollState',
    'androidx.compose.foundation.shape.RoundedCornerShape',
    'androidx.compose.foundation.background',
    'androidx.compose.foundation.clickable',
    'androidx.compose.foundation.layout.Row',
    'androidx.compose.foundation.layout.size',
    'androidx.compose.ui.draw.clip',
    'androidx.compose.ui.text.font.FontWeight',
    'androidx.compose.ui.Alignment',
]
base_imp = 'import androidx.compose.foundation.layout.padding' + NL
for imp in imp_adds:
    if imp + NL not in s:
        s = s.replace(base_imp, base_imp + imp + NL, 1)

# state after topTenItems declaration
rep('    val topTenItems = remember(sectionsMap) {',
    '    // Nxsha-style category chips: All / Movies / Series / Anime' + NL +
    '    var homeChip by rememberSaveable { mutableStateOf("all") }' + NL +
    '    val topTenItems = remember(sectionsMap) {')

# visibleHomeItems after keyedEnabledHomeItems
rep('    val keyedEnabledHomeItems = remember(enabledHomeItems) {' + NL +
    '        enabledHomeItems.withDuplicateSafeLazyKeys(HomeCatalogSettingsItem::key)' + NL +
    '    }',
    '    val keyedEnabledHomeItems = remember(enabledHomeItems) {' + NL +
    '        enabledHomeItems.withDuplicateSafeLazyKeys(HomeCatalogSettingsItem::key)' + NL +
    '    }' + NL +
    '    val visibleHomeItems = remember(keyedEnabledHomeItems, sectionsMap, homeChip) {' + NL +
    '        if (homeChip == "all") {' + NL +
    '            keyedEnabledHomeItems' + NL +
    '        } else {' + NL +
    '            keyedEnabledHomeItems.filter { item ->' + NL +
    '                if (item.isCollection) return@filter false' + NL +
    '                val section = sectionsMap[item.key] ?: return@filter false' + NL +
    '                val target = section.target as? com.nuvio.app.features.catalog.CatalogTarget.Addon' + NL +
    '                    ?: return@filter false' + NL +
    '                val cid = target.catalogId.lowercase()' + NL +
    '                when (homeChip) {' + NL +
    '                    "movies" -> cid == "movies"' + NL +
    '                    "series" -> cid == "series" || cid == "tv"' + NL +
    '                    "anime" -> cid == "anime"' + NL +
    '                    else -> true' + NL +
    '                }' + NL +
    '            }' + NL +
    '        }' + NL +
    '    }')

# hero guard
rep('            if (showHeroSlot) {' + NL +
    '                item(key = "home_hero", contentType = "hero") {',
    '            if (showHeroSlot && homeChip == "all") {' + NL +
    '                item(key = "home_hero", contentType = "hero") {')

# chips item first
rep('            if (showHeroSlot && homeChip == "all") {' + NL +
    '                item(key = "home_hero", contentType = "hero") {',
    '            item(key = "home_chips", contentType = "chips") {' + NL +
    '                HomeChipRow(' + NL +
    '                    selected = homeChip,' + NL +
    '                    sectionPadding = homeSectionPadding,' + NL +
    '                    onSelect = { homeChip = it },' + NL +
    '                )' + NL +
    '            }' + NL +
    NL +
    '            if (showHeroSlot && homeChip == "all") {' + NL +
    '                item(key = "home_hero", contentType = "hero") {')

# CW + top10 guard in main else-branch
rep('                else -> {' + NL +
    '                    homeContinueWatchingSections(' + NL +
    '                        preferences = continueWatchingPreferences,' + NL +
    '                        continueWatchingItems = continueWatchingItems,' + NL +
    '                        upcomingItems = upcomingItems,' + NL +
    '                        dataSourceKey = effectiveWatchProgressSource,' + NL +
    '                        sectionPadding = homeSectionPadding,' + NL +
    '                        layout = continueWatchingLayout,' + NL +
    '                        continueWatchingListState = continueWatchingListState,' + NL +
    '                        upcomingListState = upcomingListState,' + NL +
    '                        onItemClick = onContinueWatchingClick,' + NL +
    '                        onItemLongPress = onContinueWatchingLongPress,' + NL +
    '                        disintegrationRequest = continueWatchingDisintegrationRequest,' + NL +
    '                    )' + NL +
    NL +
    '                    if (topTenItems.isNotEmpty()) {',
    '                else -> {' + NL +
    '                    if (homeChip == "all") {' + NL +
    '                        homeContinueWatchingSections(' + NL +
    '                            preferences = continueWatchingPreferences,' + NL +
    '                            continueWatchingItems = continueWatchingItems,' + NL +
    '                            upcomingItems = upcomingItems,' + NL +
    '                            dataSourceKey = effectiveWatchProgressSource,' + NL +
    '                            sectionPadding = homeSectionPadding,' + NL +
    '                            layout = continueWatchingLayout,' + NL +
    '                            continueWatchingListState = continueWatchingListState,' + NL +
    '                            upcomingListState = upcomingListState,' + NL +
    '                            onItemClick = onContinueWatchingClick,' + NL +
    '                            onItemLongPress = onContinueWatchingLongPress,' + NL +
    '                            disintegrationRequest = continueWatchingDisintegrationRequest,' + NL +
    '                        )' + NL +
    '                    }' + NL +
    NL +
    '                    if (homeChip == "all" && topTenItems.isNotEmpty()) {')

# rows: visibleHomeItems
rep('                    keyedEnabledHomeItems.forEach { keyedSettingsItem ->',
    '                    visibleHomeItems.forEach { keyedSettingsItem ->')

# chips composable append at end
s = s + NL + NL + '''@Composable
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
'''
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('1) HomeScreen chips OK')

# ================= 2) strings =================
P = B + r'\composeApp\src\commonMain\composeResources\values\strings.xml'
s = io.open(P, encoding='utf-8', newline='').read()
if 'home_chip_all' not in s:
    rep('    <string name="home_top10_title">Top 10 Today</string>',
        '    <string name="home_top10_title">Top 10 Today</string>' + NL +
        '    <string name="home_chip_all">All</string>' + NL +
        '    <string name="home_chip_movies">Movies</string>' + NL +
        '    <string name="home_chip_series">Series</string>' + NL +
        '    <string name="home_chip_anime">Anime</string>')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('2) strings OK')

# ================= 3) Gold palette retune =================
P = B + r'\composeApp\src\commonMain\kotlin\com\nuvio\app\core\ui\ThemeColors.kt'
s = io.open(P, encoding='utf-8', newline='').read().replace('\r\n', '\n')
rep('''        nativeAccentHex = "#FFD45C",
        onSecondary = Color(0xFF111111),
        onSecondaryVariant = Color.White,
        focusRing = Color(0xFFFFD45C),
        focusBackground = Color(0xFF3D2D1A),
        background = Color(0xFF0F0E0B),
        backgroundElevated = Color(0xFF1D1A14),
        backgroundCard = Color(0xFF262116),
    )''',
'''        nativeAccentHex = "#D8B71C",
        onSecondary = Color(0xFF111111),
        onSecondaryVariant = Color(0xFF111111),
        focusRing = Color(0xFFF2D95C),
        focusBackground = Color(0xFF3A3212),
        background = Color(0xFF000000),
        backgroundElevated = Color(0xFF141414),
        backgroundCard = Color(0xFF181818),
    )''')
rep('''        secondary = Color(0xFFE8A91C),
        secondaryVariant = Color(0xFF9A6200),
        accentGradient = listOf(
            Color(0xFF8A5700),
            Color(0xFFE8A91C),
            Color(0xFFFFF1A8),
            Color(0xFFFFD45C),
            Color(0xFF9A6200),
        ),''',
'''        secondary = Color(0xFFD8B71C),
        secondaryVariant = Color(0xFFA8890F),
        accentGradient = listOf(Color(0xFFD8B71C), Color(0xFFA8890F)),''')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('3) Gold palette OK')

# ================= 4) theme defaults GOLD =================
P = B + r'\composeApp\src\commonMain\kotlin\com\nuvio\app\features\membership\ThemeAccess.kt'
s = io.open(P, encoding='utf-8', newline='').read().replace('\r\n', '\n')
s = s.replace('?: AppTheme.CRIMSON', '?: AppTheme.GOLD').replace('?: AppTheme.WHITE', '?: AppTheme.GOLD')
io.open(P, 'w', encoding='utf-8', newline='').write(s)

P = B + r'\composeApp\src\commonMain\kotlin\com\nuvio\app\features\settings\ThemeSettingsRepository.kt'
s = io.open(P, encoding='utf-8', newline='').read().replace('\r\n', '\n')
s = s.replace('MutableStateFlow(AppTheme.CRIMSON)', 'MutableStateFlow(AppTheme.GOLD)')
s = s.replace('_selectedTheme.value = AppTheme.CRIMSON', '_selectedTheme.value = AppTheme.GOLD')
s = s.replace('ThemeColors.Crimson.nativeAccentHex', 'ThemeColors.Gold.nativeAccentHex')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('4) theme defaults GOLD OK')

# ================= 5) wordmark + hero play gold =================
P = B + r'\composeApp\src\commonMain\kotlin\com\nuvio\app\features\home\components\HomeHeroSection.kt'
s = io.open(P, encoding='utf-8', newline='').read().replace('\r\n', '\n')
rep('                    color = Color(0xFFE50914),', '                    color = MaterialTheme.colorScheme.primary,')
rep('                            color = Color.White,' + NL +
    '                            contentColor = Color.Black,' + NL +
    '                            shape = RoundedCornerShape(4.dp),',
    '                            color = MaterialTheme.colorScheme.primary,' + NL +
    '                            contentColor = MaterialTheme.colorScheme.onPrimary,' + NL +
    '                            shape = RoundedCornerShape(4.dp),')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('5) hero gold OK')

# ================= 6) details play gold =================
P = B + r'\composeApp\src\commonMain\kotlin\com\nuvio\app\features\details\components\DetailActionButtons.kt'
s = io.open(P, encoding='utf-8', newline='').read().replace('\r\n', '\n')
rep('''                color = if (playEnabled) MaterialTheme.colorScheme.onBackground else MaterialTheme.colorScheme.surfaceVariant,
                contentColor = if (playEnabled) MaterialTheme.colorScheme.background else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.38f),''',
'''                color = if (playEnabled) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                contentColor = if (playEnabled) MaterialTheme.colorScheme.onPrimary else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.38f),''')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('6) details play gold OK')

# ================= 7) splash gold =================
P = B + r'\composeApp\src\androidMain\res\drawable\ic_splash_logo_gate.xml'
s = io.open(P, encoding='utf-8', newline='').read()
s = s.replace('#E50914', '#D8B71C')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('7) splash gold OK')

print('NX PATCH COMPLETE')
