function problema_10_89()
  % Problema 10.89 (Alexander y Sadiku, 3.ª ed., sección 10.9): simulador de inductancia.
  % Las entradas - copian Ven; Leq es una expresión y Zen el ejemplo numérico.
  R1 = 1e3; R2 = 1e3; R3 = 1e3; R4 = 1e3;
  C = 1e-6; w = 1e3;
  Ven = 1;
  V2 = Ven * (1 + R2/R1);
  V4 = Ven - (V2 - Ven) / (R3*1i*w*C);
  Ien = (Ven - V4) / R4;
  printf('Leq = %s\n', '$\dfrac{R_1R_3R_4}{R_2}C$');
  printf('ejemplo Zen = %.6g%+.6gi Ω\n', partes(Ven / Ien));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
