function ejemplo_11_9()
  % Ejemplo 11.9 (Alexander y Sadiku, 3.ª ed., sección 11.5, p. 472): potencia aparente y fp de una carga en serie.
  % |S| = Vrms Irms; fp = cos(θv − θi); Z = V/I = R − jX, C = 1/(ωX).
  % Respuesta del libro: S = 240 VA, fp = 0.866 adelantado, R = 25.98 Ω, C = 212.2 µF.
  V = 120 * exp(-1i * deg2rad(20));   % V, pico
  I = 4 * exp(1i * deg2rad(10));      % A, pico
  omega = 100 * pi;                   % rad/s
  Z = V / I;
  fp = cos(angle(V) - angle(I));
  if imag(Z) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('|S| = %.6g VA\n', abs(V) / sqrt(2) * abs(I) / sqrt(2));
  printf('fp = %.6g\n', fp);
  printf('fp es = %s\n', tipo);
  printf('R = %.6g Ω\n', real(Z));
  printf('C = %.6g µF\n', 1 / (omega * -imag(Z)) * 1e6);
end
