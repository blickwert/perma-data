<?php
/**
 * Template Name: Rechtstext (Titel links, Inhaltsverzeichnis rechts)
 *
 * Heller Abschnitt mit „Rechtliches“, Seitentitel und dem Text; ein Inhaltsverzeichnis (.bw-toc) im Text
 * steht ab 1001 px als Spalte rechts.
 *
 * @package PermaMind
 */

declare(strict_types=1);

get_header();
?>
<main id="oben" class="bw-main">
	<?php while ( have_posts() ) : the_post(); ?>
		<section class="wp-block-group bw-block bw-legal is-style-section-neutral">
			<div class="wp-block-group bw-container">
				<div class="wp-block-group bw-section-head">
					<p class="bw-eyebrow"><?php esc_html_e( 'Rechtliches', 'perma-mind' ); ?></p>
					<h1 class="bw-heading-section wp-block-post-title"><?php the_title(); ?></h1>
				</div>
				<div class="entry-content bw-prose wp-block-post-content is-layout-flow wp-block-post-content-is-layout-flow">
					<?php the_content(); ?>
				</div>
			</div>
		</section>
	<?php endwhile; ?>
</main>
<?php
get_footer();
