<?php
/**
 * Kopfbereich: <head>, Sprunglink und Kopfzeile.
 * Variante über get_header( null, [ 'accent' => true ] ): Kopfzeile im Akzent-Verlauf mit hellem Logo (Angebotsseiten).
 *
 * @package PermaMind
 */

declare(strict_types=1);

$bw_accent = ! empty( $args['accent'] );
?><!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="skip-link screen-reader-text" href="#oben"><?php esc_html_e( 'Zum Inhalt springen', 'perma-mind' ); ?></a>
<header class="bw-header<?php echo $bw_accent ? ' bw-header--accent' : ''; ?>">
	<?php get_template_part( 'template-parts/header-bar', null, [ 'accent' => $bw_accent ] ); ?>
</header>
