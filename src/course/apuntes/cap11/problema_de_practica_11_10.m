function problema_de_practica_11_10()
  % Problema de práctica 11.10 (Alexander y Sadiku, 3.ª ed., sección 11.5, p. 473): fp visto desde la fuente.
  % Z = 10 + j4 ∥ (8 − j6); fp = cos(∠Z); P = Vrms Irms fp; comprobación con los dos resistores.
  % Respuesta del libro: fp = 0.936 atrasado, P = 118 W.
  V = 40;                     % V rms
  ZL = 4i; Z86 = 8 - 6i;      % Ω
  Z = 10 + ZL * Z86 / (ZL + Z86);
  I = V / Z;
  I86 = I * ZL / (ZL + Z86);
  fp = real(Z) / abs(Z);
  if imag(Z) > 0
    tipo = 'atrasado';
  else
    tipo = 'adelantado';
  end
  printf('Z = %.6g%+.6gj Ω\n', partes(Z));
  printf('fp = %.6g\n', fp);
  printf('fp es = %s\n', tipo);
  printf('Irms = %.6g A\n', abs(I));
  printf('P = %.6g W\n', V * abs(I) * fp);
  printf('P de los resistores = %.6g W\n', abs(I)^2 * 10 + abs(I86)^2 * 8);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
