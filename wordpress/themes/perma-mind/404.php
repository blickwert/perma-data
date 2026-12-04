<?php
/**
 * Fehlerseite 404 (Inhalt: Pattern perma-mind/not-found).
 *
 * @package PermaMind
 */

declare(strict_types=1);

get_header();
?>
<main id="oben" class="bw-main">
	<?php echo do_blocks( '<!-- wp:pattern {"slug":"perma-mind/not-found"} /-->' ); // phpcs:ignore WordPress.Security.EscapeOutput ?>
</main>
<?php
get_footer();
