function problema_15_16()
  % Problema 15.16 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): pulso con una muesca.
  % Respuesta literal (texto) y comprobación en s = 3 contra la integral de la definición.
  printf('F(s) = %s\n', '$\frac{5 - 3e^{-s} + 3e^{-3s} - 5e^{-4s}}{s}$');
  [f, F, cortes, impulsos] = deal(@(t) 5 * (t < 1) + 2 * (t >= 1 & t < 3) + 5 * (t >= 3 & t < 4), @(s) (5 - 3 * exp(-s) + 3 * exp(-3 * s) - 5 * exp(-4 * s)) / s, [1 3 4], []);
  printf('F(3) por la definición = %s\n', numeros(laplace(f, 3, cortes, impulsos)));
  printf('F(3) por la fórmula = %s\n', numeros(F(3)));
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
