function problema_de_practica_10_8()
  % Problema de práctica 10.8 (Alexander y Sadiku, 3.ª ed., sección 10.6, p. 428): equivalente de Thevenin.
  % Figura 10.24: Zth = (6 + j2) ∥ (−j4) + 10; Vth = divisor sobre −j4; Isc en el circuito original.
  % Respuesta del libro: Zth = 12.4 − j3.2 Ω, Vth = 18.97∠−51.57° V.
  par = @(a, b) a * b / (a + b);
  Vs = 30 * exp(1i * 20 * pi / 180);
  Zth = par(6 + 2i, -4i) + 10;
  Vth = Vs * (-4i) / (6 + 2i - 4i);
  Zp = par(-4i, 10);
  Isc = Vs / (6 + 2i + Zp) * Zp / 10;
  printf('Zth = %.6g%+.6gj Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gj V\n', partes(Vth));
  printf('Isc = %.6g%+.6gj A\n', partes(Isc));
  printf('Vth/Isc = %.6g%+.6gj Ω\n', partes(Vth / Isc));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
