function problema_15_10()
  % Problema 15.10 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): derivada de t·e^(−t)cos t, por dos caminos.
  % Respuesta literal (texto) y G(3) por la definición, por la fórmula y por s F(s) - f(0).
  printf('G(s) = %s\n', '$\frac{s^{3} + 2s^{2}}{(s^{2} + 2s + 2)^{2}}$');
  [f, F, cortes, impulsos] = deal(@(t) exp(-t) .* (cos(t) - t .* cos(t) - t .* sin(t)), @(s) (s^3 + 2 * s^2) / (s^2 + 2 * s + 2)^2, [], []);
  printf('G(3) por la definición = %s\n', numeros(laplace(f, 3, cortes, impulsos)));
  printf('G(3) por la fórmula = %s\n', numeros(F(3)));
  printf('G(3) por s·F(s), porque f(0) es 0 = %s\n', numeros(3 * laplace(@(t) t .* exp(-t) .* cos(t), 3, [], [])));
end

function F = laplace(f, s, cortes, impulsos)
  % Integral de f(t) e^(-st) desde 0-, más los impulsos de f (filas [A n T]): A delta^(n)(t - T) aporta
  % A s^n e^(-sT). La integral va de 0 a 40 s por tramos entre los cortes (los saltos de f); la cola es despreciable.
  puntos = unique([0, cortes(cortes > 0 & cortes < 40), 40]);
  F = 0;
  for k = 1:numel(puntos) - 1
    F = F + integral(@(t) f(t) .* exp(-s * t), puntos(k), puntos(k + 1), 'AbsTol', 1e-12, 'RelTol', 1e-10);
  end
  for k = 1:size(impulsos, 1)
    F = F + impulsos(k, 1) * s^impulsos(k, 2) * exp(-s * impulsos(k, 3));
  end
end

function texto = numeros(valores)
  % Texto de uno o varios números: 6 cifras, complejos como a+bj y las partes de redondeo en cero.
  cero = 1e-9 * max(abs(valores(:)));   % menor que esto, relativo al mayor, es redondeo
  partes = cell(1, numel(valores));
  for k = 1:numel(valores)
    re = real(valores(k));
    im = imag(valores(k));
    if abs(re) <= cero, re = 0; end
    if abs(im) <= cero, im = 0; end
    partes{k} = sprintf('%.6g', re + 0);
    if im ~= 0, partes{k} = [partes{k} sprintf('%+.6gj', im)]; end
  end
  texto = strjoin(partes, ', ');
end
