<?php
/**
 * Fallback-Vorlage (Beiträge, Archive). Die Website nutzt Seiten; Beiträge erscheinen hier als einfache Liste.
 *
 * @package PermaMind
 */

declare(strict_types=1);

get_header();
?>
<main id="oben" class="bw-main">
	<div class="bw-container bw-block">
		<?php if ( have_posts() ) : ?>
			<?php while ( have_posts() ) : the_post(); ?>
				<article <?php post_class(); ?>>
					<h2 class="bw-card__title"><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h2>
					<?php the_excerpt(); ?>
				</article>
			<?php endwhile; ?>
			<?php the_posts_pagination(); ?>
		<?php else : ?>
			<p><?php esc_html_e( 'Keine Inhalte gefunden.', 'perma-mind' ); ?></p>
		<?php endif; ?>
	</div>
</main>
<?php
get_footer();
