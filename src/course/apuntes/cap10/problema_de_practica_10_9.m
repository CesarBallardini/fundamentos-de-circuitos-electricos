function problema_de_practica_10_9()
  % Problema de práctica 10.9 (Alexander y Sadiku, 3.ª ed., sección 10.6, p. 429): Thevenin con fuente dependiente.
  % Figura 10.27: Vth con a y b abiertos; Zth con 1 A de prueba; Isc como comprobación.
  % Respuesta del libro: Zth = 4.473∠−7.64° Ω, Vth = 7.35∠72.9° V.
  Z1 = 4 - 2i; Z2 = 8 + 4i;
  Vo = -5 / (1 / Z2 + 0.2);
  VL = 0.2 * Vo * Z1;
  Vth = VL - Vo;
  Vo_p = -1 / (1 / Z2 + 0.2);
  Zth = -Vo_p * (Z1 / Z2 + 1);
  Vo_c = -5 / (1 / Z1 + 1 / Z2);
  Isc = Vo_c / Z2 + 5 + 0.2 * Vo_c;
  printf('Vth = %.6g%+.6gj V\n', partes(Vth));
  printf('Zth = %.6g%+.6gj Ω\n', partes(Zth));
  printf('Isc = %.6g%+.6gj A\n', partes(Isc));
  printf('Vth/Isc = %.6g%+.6gj Ω\n', partes(Vth / Isc));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
