<?php
    header("Content-type: text/vnd.wap.wml; charset=utf-8");
    echo "<?xml version=\"1.0\" encoding=\"UTF-8\"?>";

    $copyright = "<p align='center' mode='wrap'>&#169; ". date("Y") ." Renaud G.</p>";
?>

<!DOCTYPE wml PUBLIC "-//WAPFORUM//DTD WML 1.1//EN" "http://www.wapforum.org/DTD/wml_1.1.xml">

<wml>
    <card id="main" title="Renaud G. Portail">
        <do name='crypto' type='options' label="Cryptos">
            <go href="cryptos.php"/>
        </do>
        <do name='iss' type='options' label="People in space">
            <go href="iss.php"/>
        </do>
        <p align="center">
            <img src="images/logo.wbmp" width="50" height="50" alt="Logo"/><br/>
        </p>
        <p mode="wrap">Welcome to this sample WML page.<br/></p>

        <p>
            <a href='cryptos.php'>Cryptos prices</a><br/>
            <a href='iss.php'>People in space</a><br/>
            <a href='test.php'>Offline test</a><br/>
        </p>

        <?php echo $copyright; ?>
    </card>
</wml>
