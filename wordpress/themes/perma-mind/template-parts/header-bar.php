<?php
/**
 * Kopfzeile: Logo, Hauptmenü (Design › Menüs, Position „Hauptmenü“), Button(s) aus Menüpunkten mit der
 * CSS-Klasse „bw-nav__cta“, Menüknopf für Handy und Tablet (bis 1000 px).
 *
 * @package PermaMind
 */

declare(strict_types=1);

use BW\PermaMind\Customizer;
use BW\PermaMind\Menus;

$bw_accent = ! empty( $args['accent'] );
?>
<div class="bw-header__bar">
	<div class="bw-header__logo">
		<?php if ( $bw_accent ) : ?>
			<a href="<?php echo esc_url( home_url( '/' ) ); ?>" rel="home"><?php echo Customizer::logo_light(); // phpcs:ignore WordPress.Security.EscapeOutput ?></a>
		<?php elseif ( has_custom_logo() ) : ?>
			<?php the_custom_logo(); ?>
		<?php else : ?>
			<a href="<?php echo esc_url( home_url( '/' ) ); ?>" rel="home" class="bw-header__site-title"><?php bloginfo( 'name' ); ?></a>
		<?php endif; ?>
	</div>

	<?php if ( has_nav_menu( Menus::PRIMARY ) ) : ?>
		<nav class="bw-nav" id="bw-nav" aria-label="<?php esc_attr_e( 'Hauptnavigation', 'perma-mind' ); ?>">
			<?php
			wp_nav_menu(
				[
					'theme_location' => Menus::PRIMARY,
					'container'      => false,
					'menu_class'     => 'bw-nav__list',
					'depth'          => 2,
					'fallback_cb'    => false,
				]
			);
			?>
		</nav>
	<?php endif; ?>

	<?php $bw_cta = Menus::cta_items(); ?>
	<?php if ( $bw_cta ) : ?>
		<div class="wp-block-buttons bw-header__cta">
			<?php foreach ( $bw_cta as $bw_item ) : ?>
				<div class="wp-block-button<?php echo $bw_accent ? ' is-style-light' : ''; ?>"><a class="wp-block-button__link wp-element-button" href="<?php echo esc_url( $bw_item['url'] ); ?>"><?php echo esc_html( $bw_item['title'] ); ?></a></div>
			<?php endforeach; ?>
		</div>
	<?php endif; ?>

	<?php if ( has_nav_menu( Menus::PRIMARY ) ) : ?>
		<button type="button" class="bw-nav__toggle" aria-controls="bw-nav" aria-expanded="false" data-label-open="<?php esc_attr_e( 'Menü öffnen', 'perma-mind' ); ?>" data-label-close="<?php esc_attr_e( 'Menü schließen', 'perma-mind' ); ?>">
			<span class="bw-nav__toggle-open"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true" focusable="false"><path d="M5 9h14M5 15h14"/></svg></span>
			<span class="bw-nav__toggle-close"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true" focusable="false"><path d="M6 6l12 12M18 6L6 18"/></svg></span>
			<span class="screen-reader-text"><?php esc_html_e( 'Menü öffnen', 'perma-mind' ); ?></span>
		</button>
	<?php endif; ?>
</div>
