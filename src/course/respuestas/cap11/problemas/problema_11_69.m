function problema_11_69()
  % Problema 11.69 (Alexander y Sadiku, 3.ª ed., sección 11.8): factor de potencia de una carga y su corrección.
  % S = Vrms²/Z*; fp = P/|S|; C = Q/(ωVrms²).
  Vrms = 120; omega = 2 * pi * 60;
  S = Vrms^2 / conj(10 + 12i);
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('a) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
  printf('b) P = %.6g W\n', real(S));
  printf('c) C = %.6g F\n', imag(S) / (omega * Vrms^2));
end
