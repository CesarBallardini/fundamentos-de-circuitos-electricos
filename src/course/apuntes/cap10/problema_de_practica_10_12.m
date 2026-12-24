function problema_de_practica_10_12()
  % Problema de práctica 10.12 (Alexander y Sadiku, 3.ª ed., sección 10.7, p. 432): no inversor con un capacitor.
  % Figura 10.34: G = 1 + Zf/R, con Zf = R ∥ 1/(jωC); R = 10 kΩ, C = 1 µF, ω = 1000 rad/s.
  % Respuesta del libro: 1.015 y −5.599°.
  R = 10e3; C = 1e-6; w = 1000;
  Zf = R / (1 + 1i * w * R * C);
  G = 1 + Zf / R;
  printf('G = %.6g%+.6gj\n', partes(G));
  printf('|G| = %.6g\n', abs(G));
  printf('fase = %.6g °\n', angle(G) * 180 / pi);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
