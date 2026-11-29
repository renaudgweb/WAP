<?php
    header("Content-type: text/vnd.wap.wml; charset=utf-8");
    header("Cache-Control: no-cache");
    echo "<?xml version=\"1.0\" encoding=\"UTF-8\"?>";

	date_default_timezone_set("UTC");
	$today = date("D M j G:i:s T Y");

    $copyright = "<p align='center' mode='wrap'>&#169; ". date("Y") ." Renaud G.</p>";

	// Page sans réseau pour le labo hors ligne : affiche ce que la passerelle transmet du téléphone.
	// Échappe pour XML, puis double les "$" (marqueur de variable WML).
	function wml($s) {
		return str_replace('$', '$$', htmlspecialchars((string) $s, ENT_XML1 | ENT_QUOTES, 'UTF-8'));
	}
	$agent = wml($_SERVER['HTTP_USER_AGENT'] ?? 'n/a');
?>

<!DOCTYPE wml PUBLIC "-//WAPFORUM//DTD WML 1.1//EN" "http://www.wapforum.org/DTD/wml_1.1.xml">

<wml>
    <card id="test" title="Offline test">
        <do name='main' type='prev' label="Home">
            <go href="index.php"/>
        </do>
        <p mode="wrap">It works: this page needs no Internet.<br/></p>
        <p mode="wrap"><?php echo $today; ?><br/></p>
        <p mode="wrap"><i>Browser</i> : <?php echo $agent; ?><br/></p>

        <p>
            <br/><a href='index.php'>Home</a><br/>
        </p>

        <?php echo $copyright; ?>
    </card>
</wml>
