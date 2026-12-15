function problema_11_39()
  % Problema 11.39 (Alexander y Sadiku, 3.ª ed., sección 11.5): factor de potencia de un motor y su corrección.
  % S = Vrms²/Z*; fp = P/|S|; C = Q/(ωVrms²).
  Vrms = 220; omega = 2 * pi * 60;   % V, rad/s
  Z = 4.2 + 3.6i;                    % Ω
  S = Vrms^2 / conj(Z);
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('a) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
  printf('P = %.6g W\n', real(S));
  printf('Q = %.6g VAR\n', imag(S));
  printf('b) C = %.6g F\n', imag(S) / (omega * Vrms^2));
end
