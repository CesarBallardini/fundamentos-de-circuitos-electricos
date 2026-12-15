function problema_11_45()
  % Problema 11.45 (Alexander y Sadiku, 3.ª ed., sección 11.6): valores eficaces y potencia con componentes de continua.
  % Rms en cuadratura; P = V0 I0 + ½VmIm cos(θv − θi), con θv = 0 y θi = 90°.
  Vrms = sqrt(20^2 + 60^2 / 2);
  Irms = sqrt(1^2 + 0.5^2 / 2);
  P = 20 * 1 + 0.5 * 60 * 0.5 * cos(deg2rad(0 - 90));
  printf('a) Vrms = %.6g V\n', Vrms);
  printf('a) Irms = %.6g A\n', Irms);
  printf('b) P = %.6g W\n', P);
end
