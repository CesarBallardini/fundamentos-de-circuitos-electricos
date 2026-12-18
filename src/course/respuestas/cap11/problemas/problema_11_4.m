function problema_11_4()
  % Problema 11.4 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia de los resistores y de la fuente.
  % Nodal en b: (Vb − Vs)/5 + Vb/(j4) + Vb/(8 − j6) = 0; P = ½|I|²R.
  Vs = 20 * exp(1i * deg2rad(30));   % V, pico
  Z8 = 8 - 6i;                       % Ω
  Vb = (Vs / 5) / (1 / 5 + 1 / 4i + 1 / Z8);   % nodal en b
  I5 = (Vs - Vb) / 5;
  I8 = Vb / Z8;
  printf('P 5 Ω = %.6g W\n', 0.5 * abs(I5)^2 * 5);
  printf('P 8 Ω = %.6g W\n', 0.5 * abs(I8)^2 * 8);
  printf('P fuente, entregada = %.6g W\n', 0.5 * real(Vs * conj(I5)));
end
