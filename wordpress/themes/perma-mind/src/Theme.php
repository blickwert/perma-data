<?php
/**
 * Theme setup (classic theme with theme.json): supports, assets, block styles, menus, Customizer, custom blocks.
 *
 * @package PermaMind
 */

declare(strict_types=1);

namespace BW\PermaMind;

final class Theme {

	public const SLUG    = 'perma-mind';
	public const VERSION = '0.15.0';

	private static ?Theme $instance = null;

	public static function instance(): Theme {
		return self::$instance ??= new self();
	}

	public function boot(): void {
		add_action( 'after_setup_theme', [ $this, 'setup' ] );
		add_action( 'wp_enqueue_scripts', [ $this, 'enqueue' ] );
		add_action( 'init', [ $this, 'register' ] );
		( new Blocks() )->boot();
		( new HeroImage() )->boot();
		( new ThemeImages() )->boot();
		( new Menus() )->boot();
		( new Customizer() )->boot();
		// Classic themes load the whole block library CSS by default; only load the CSS of blocks on the page.
		add_filter( 'should_load_separate_core_block_assets', '__return_true' );
	}

	public function setup(): void {
		add_theme_support( 'title-tag' );
		add_theme_support( 'html5', [ 'search-form', 'gallery', 'caption', 'style', 'script', 'navigation-widgets' ] );
		add_theme_support( 'responsive-embeds' );
		add_theme_support( 'custom-logo', [ 'height' => 382, 'width' => 1200, 'flex-height' => true, 'flex-width' => true, 'unlink-homepage-logo' => false ] );
		add_theme_support( 'wp-block-styles' );
		add_theme_support( 'editor-styles' );
		remove_theme_support( 'core-block-patterns' );
		add_editor_style( [ 'assets/css/tokens.css', 'assets/css/components.css' ] );
		load_theme_textdomain( self::SLUG, get_template_directory() . '/languages' );
	}

	public function enqueue(): void {
		$uri = get_theme_file_uri( 'assets/css/' );
		// The tokens are small: inline them instead of one more render-blocking request.
		wp_register_style( 'bw-perma-mind-tokens', false, [], self::VERSION );
		wp_add_inline_style( 'bw-perma-mind-tokens', (string) file_get_contents( get_theme_file_path( 'assets/css/tokens.css' ) ) );
		wp_enqueue_style( 'bw-perma-mind-tokens' );
		wp_enqueue_style( 'bw-perma-mind-components', $uri . 'components.css', [ 'bw-perma-mind-tokens' ], $this->asset_version( 'components.css' ) );
		wp_enqueue_script( 'bw-perma-mind-front', get_theme_file_uri( 'assets/js/front.js' ), [], self::VERSION, [ 'strategy' => 'defer', 'in_footer' => true ] );
	}

	public function register(): void {
		register_block_pattern_category( self::SLUG, [ 'label' => __( 'PERMA Mind: Abschnitte', 'perma-mind' ) ] );
		BlockStyles::register();
	}

	private function asset_version( string $file ): string {
		$path = get_theme_file_path( 'assets/css/' . $file );
		return is_readable( $path ) ? self::VERSION . '.' . (string) filemtime( $path ) : self::VERSION;
	}
}
