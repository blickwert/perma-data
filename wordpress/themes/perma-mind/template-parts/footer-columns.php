<?php
/**
 * Spalten des Fußbereichs. Leere Angaben und Menüs ohne Position werden ausgelassen.
 *
 * @package PermaMind
 */

declare(strict_types=1);

use BW\PermaMind\Customizer;
use BW\PermaMind\Menus;

$bw_address = Customizer::address();
$bw_phone   = Customizer::phone();
$bw_mail    = Customizer::mail();
?>
<div class="bw-container bw-footer__inner">
	<div class="bw-footer__col">
		<div class="bw-footer__logo"><?php echo Customizer::logo_light( '', true ); // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
	</div>

	<?php if ( $bw_address || $bw_phone || $bw_mail ) : ?>
		<div class="bw-footer__col">
			<p class="bw-footer__title"><?php esc_html_e( 'Kontakt', 'perma-mind' ); ?></p>
			<?php if ( $bw_address ) : ?>
				<p><?php echo esc_html( $bw_address ); ?></p>
			<?php endif; ?>
			<?php if ( $bw_phone ) : ?>
				<p><?php esc_html_e( 'Tel:', 'perma-mind' ); ?> <?php echo esc_html( $bw_phone ); ?></p>
			<?php endif; ?>
			<?php if ( $bw_mail ) : ?>
				<p><?php esc_html_e( 'Mail:', 'perma-mind' ); ?> <a href="mailto:<?php echo esc_attr( antispambot( $bw_mail ) ); ?>"><?php echo esc_html( antispambot( $bw_mail ) ); ?></a></p>
			<?php endif; ?>
		</div>
	<?php endif; ?>

	<?php if ( has_nav_menu( Menus::SOCIAL ) ) : ?>
		<div class="bw-footer__col bw-footer__col--social">
			<p class="bw-footer__title"><?php esc_html_e( 'Social Media', 'perma-mind' ); ?></p>
			<nav aria-label="<?php esc_attr_e( 'Social Media', 'perma-mind' ); ?>">
				<?php
				wp_nav_menu(
					[
						'theme_location' => Menus::SOCIAL,
						'container'      => false,
						'menu_class'     => 'bw-footer__social',
						'depth'          => 1,
						'fallback_cb'    => false,
					]
				);
				?>
			</nav>
		</div>
	<?php endif; ?>

	<?php if ( has_nav_menu( Menus::FOOTER ) ) : ?>
		<nav class="bw-footer__col bw-footer__col--legal" aria-label="<?php esc_attr_e( 'Fußmenü', 'perma-mind' ); ?>">
			<?php
			wp_nav_menu(
				[
					'theme_location' => Menus::FOOTER,
					'container'      => false,
					'menu_class'     => 'bw-footer__links',
					'depth'          => 1,
					'fallback_cb'    => false,
				]
			);
			?>
		</nav>
	<?php endif; ?>
</div>
