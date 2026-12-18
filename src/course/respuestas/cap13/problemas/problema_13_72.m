function problema_13_72()
  % Problema 13.72 (Alexander y Sadiku, 3.ª ed., sección 13.7): banco Δ-Y de tres transformadores.
  % Cada unidad lleva S/3; delta: IL = sqrt(3) Ifase; estrella: IL = Ifase.
  Vp = 12470; Vs = 7200; S = 60e6;
  Ip = S / 3 / Vp; Is = S / 3 / Vs;   % corrientes de los devanados
  printf('n = %.6g\n', Vs / Vp);
  printf('I devanado primario = %.6g A\n', Ip);
  printf('I devanado secundario = %.6g A\n', Is);
  printf('I línea entrada = %.6g A\n', sqrt(3) * Ip);
  printf('I línea salida = %.6g A\n', Is);
  printf('V línea salida = %.6g V\n', sqrt(3) * Vs);
end
