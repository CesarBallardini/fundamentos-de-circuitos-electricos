function problema_13_76()
  % Problema 13.76 (Alexander y Sadiku, 3.ª ed., sección 13.7): banco Y-Δ con un alimentador.
  % Por fase en estrella: Vs = 240/sqrt(3) + I (0.05 + j0.1); ILp = |S|/(sqrt(3) 2640).
  IL = 60e3 / (sqrt(3) * 240);
  I_linea = IL * exp(1j * acos(0.85));   % en adelanto respecto de la tensión de fase de la carga
  Vs = 240 / sqrt(3) + I_linea * (0.05 + 0.1j);   % tensión de fase en el secundario
  S = 3 * Vs * conj(I_linea);
  printf('IL carga = %.6g A\n', IL);
  printf('VL secundario = %.6g V\n', sqrt(3) * abs(Vs));
  printf('IL primario = %.6g A\n', abs(S) / (sqrt(3) * 2640));
end
