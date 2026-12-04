<?php
/**
 * Customizer: contact details and the light logo for the header of the offer pages and the footer.
 *
 * Stored as options (not theme mods) and registered for the REST API, so they can also be set
 * through wp/v2/settings. Empty values hide the line; without a light logo the theme's white SVG is used.
 *
 * @package PermaMind
 */

declare(strict_types=1);

namespace BW\PermaMind;

final class Customizer {

	public const ADDRESS    = 'bw_perma_contact_address';
	public const PHONE      = 'bw_perma_contact_phone';
	public const MAIL       = 'bw_perma_contact_mail';
	public const LOGO_LIGHT = 'bw_perma_logo_light';

	public function boot(): void {
		add_action( 'init', [ $this, 'register_settings' ] );
		add_action( 'customize_register', [ $this, 'register' ] );
	}

	public function register_settings(): void {
		$text = [ 'type' => 'string', 'show_in_rest' => true, 'default' => '', 'sanitize_callback' => 'sanitize_text_field' ];
		register_setting( 'perma-mind', self::ADDRESS, $text + [ 'description' => 'Adresse im Fußbereich' ] );
		register_setting( 'perma-mind', self::PHONE, $text + [ 'description' => 'Telefon im Fußbereich' ] );
		register_setting( 'perma-mind', self::MAIL, [ 'sanitize_callback' => 'sanitize_email' ] + $text + [ 'description' => 'E-Mail im Fußbereich' ] );
		register_setting(
			'perma-mind',
			self::LOGO_LIGHT,
			[
				'type'              => 'integer',
				'show_in_rest'      => true,
				'default'           => 0,
				'sanitize_callback' => 'absint',
				'description'       => 'Helles Logo (Mediathek-ID) für die Angebotsseiten und den Fußbereich',
			]
		);
	}

	public function register( \WP_Customize_Manager $wp_customize ): void {
		$wp_customize->add_section( 'bw_perma_contact', [ 'title' => __( 'PERMA: Kontaktdaten', 'perma-mind' ), 'priority' => 30 ] );
		foreach ( [
			self::ADDRESS => [ __( 'Adresse', 'perma-mind' ), 'text', 'sanitize_text_field' ],
			self::PHONE   => [ __( 'Telefon', 'perma-mind' ), 'text', 'sanitize_text_field' ],
			self::MAIL    => [ __( 'E-Mail', 'perma-mind' ), 'email', 'sanitize_email' ],
		] as $id => [ $label, $type, $sanitize ] ) {
			$wp_customize->add_setting( $id, [ 'type' => 'option', 'sanitize_callback' => $sanitize ] );
			$wp_customize->add_control( $id, [ 'label' => $label, 'section' => 'bw_perma_contact', 'type' => $type ] );
		}

		$wp_customize->add_setting( self::LOGO_LIGHT, [ 'type' => 'option', 'sanitize_callback' => 'absint' ] );
		$wp_customize->add_control(
			new \WP_Customize_Media_Control(
				$wp_customize,
				self::LOGO_LIGHT,
				[
					'label'       => __( 'Helles Logo', 'perma-mind' ),
					'description' => __( 'Für dunkle Flächen: Kopfbereich der Angebotsseiten und Fußbereich. Leer = weißes Logo des Themes.', 'perma-mind' ),
					'section'     => 'title_tagline',
					'mime_type'   => 'image',
					'priority'    => 9,
				]
			)
		);
	}

	public static function address(): string {
		return (string) get_option( self::ADDRESS, '' );
	}

	public static function phone(): string {
		return (string) get_option( self::PHONE, '' );
	}

	public static function mail(): string {
		return (string) get_option( self::MAIL, '' );
	}

	/** Light logo as <img>: media library image if set, otherwise the theme's white SVG. */
	public static function logo_light( string $class = '', bool $lazy = false ): string {
		$alt = get_bloginfo( 'name' ) . ' – ' . get_bloginfo( 'description' );
		$id  = (int) get_option( self::LOGO_LIGHT, 0 );
		if ( $id && wp_attachment_is_image( $id ) ) {
			$attr = [ 'class' => $class ];
			if ( $lazy ) {
				$attr['loading'] = 'lazy';
			}
			if ( '' === trim( (string) get_post_meta( $id, '_wp_attachment_image_alt', true ) ) ) {
				$attr['alt'] = $alt;
			}
			return wp_get_attachment_image( $id, 'medium_large', false, $attr );
		}
		$url  = get_theme_file_uri( 'assets/images/logo-white.svg' );
		$size = ThemeImages::size( $url ) ?? [ 377, 120 ];
		return sprintf(
			'<img src="%s" alt="%s" width="%d" height="%d"%s%s>',
			esc_url( $url ),
			esc_attr( $alt ),
			$size[0],
			$size[1],
			'' !== $class ? ' class="' . esc_attr( $class ) . '"' : '',
			$lazy ? ' loading="lazy" decoding="async"' : ''
		);
	}
}
