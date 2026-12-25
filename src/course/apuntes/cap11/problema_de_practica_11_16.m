function problema_de_practica_11_16()
  % Problema de práctica 11.16 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 486): la lectura de un wattímetro.
  % La bobina de tensión mide la tensión de la fuente: P = Re(V I*), con Z = 4 − j2 + (j9 ∥ 12).
  % Respuesta del libro: 1437 W.
  V = 120 * exp(1i * deg2rad(30));   % V rms
  Zp = 1 / (1/9i + 1/12);
  Z = 4 - 2i + Zp;
  I = V / Z;
  Vp = I * Zp;
  printf('Z = %.6g%+.6gj Ω\n', partes(Z));
  printf('I = %.6g%+.6gj A\n', partes(I));
  printf('P wattímetro = %.6g W\n', real(V * conj(I)));
  printf('P de los resistores = %.6g W\n', abs(I)^2 * 4 + abs(Vp)^2 / 12);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
