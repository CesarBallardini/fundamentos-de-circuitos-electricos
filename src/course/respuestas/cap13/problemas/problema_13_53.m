function problema_13_53()
  % Problema 13.53 (Alexander y Sadiku, 3.ª ed., sección 13.5): máxima potencia con una fuente de corriente.
  % Thevenin del primario: 20 V y 8 ohm; 200/n^2 = 8; con n = 10, reflejada de 2 ohm.
  VTh = 4 * 5; RTh = 5 + 3;
  I_n10 = VTh / (RTh + 200 / 10^2);
  printf('n = %.6g\n', sqrt(200 / RTh));
  printf('Pmáx = %.6g W\n', VTh^2 / (4 * RTh));
  printf('P con n = 10 = %.6g W\n', I_n10^2 * 200 / 10^2);
end
