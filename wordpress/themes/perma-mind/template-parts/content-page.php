<?php
/**
 * Hauptbereich einer Seite mit dem Inhalt aus dem Block-Editor.
 *
 * @package PermaMind
 */

declare(strict_types=1);
?>
<main id="oben" class="bw-main">
	<?php while ( have_posts() ) : the_post(); ?>
		<div class="entry-content wp-block-post-content is-layout-flow wp-block-post-content-is-layout-flow">
			<?php the_content(); ?>
		</div>
	<?php endwhile; ?>
</main>
