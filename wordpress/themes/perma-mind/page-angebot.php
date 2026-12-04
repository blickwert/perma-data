<?php
/**
 * Template Name: Angebotsseite (Kopfbereich im Akzent-Verlauf)
 *
 * Wie die Standardseite, aber mit Kopfzeile im Verlauf der Akzentfarbe und hellem Logo.
 *
 * @package PermaMind
 */

declare(strict_types=1);

get_header( null, [ 'accent' => true ] );
get_template_part( 'template-parts/content-page' );
get_footer();
