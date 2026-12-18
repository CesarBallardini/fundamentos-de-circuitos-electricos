function problema_15_9()
  % Problema 15.9 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): rampa y exponencial retardadas, coseno y pulso.
  % Respuestas literales (texto) y comprobación en s = 3 contra la integral de la definición.
  printf('a) F(s) = %s\n', '$\frac{-2s + 1}{s^{2}}e^{-2s}$');
  printf('b) F(s) = %s\n', '$\frac{0.03663}{s + 4}e^{-s}$');
  printf('c) F(s) = %s\n', '$\frac{2.702s + 8.415}{s^{2} + 4}$');
  printf('d) F(s) = %s\n', '$\frac{6}{s}e^{-2s} - \frac{6}{s}e^{-4s}$');
  % Cada fila: inciso, f(t) (para t > 0), F(s) de la respuesta, saltos de f e impulsos de f [A n T].
  pares = {
    'a', @(t) (t - 4) .* (t >= 2), @(s) (-2 * s + 1) / s^2 * exp(-2 * s), 2, [];
    'b', @(t) 2 * exp(-4 * t) .* (t >= 1), @(s) 2 * exp(-4) / (s + 4) * exp(-s), 1, [];
    'c', @(t) 5 * cos(2 * t - 1), @(s) (5 * cos(1) * s + 10 * sin(1)) / (s^2 + 4), [], [];
    'd', @(t) 6 * (t >= 2 & t < 4), @(s) 6 / s * exp(-2 * s) - 6 / s * exp(-4 * s), [2 4], [];
  };
  for k = 1:size(pares, 1)
    [inciso, f, F, cortes, impulsos] = pares{k, :};
    printf('%s) F(3) por la definición = %s\n', inciso, numeros(laplace(f, 3, cortes, impulsos)));
    printf('%s) F(3) por la fórmula = %s\n', inciso, numeros(F(3)));
  end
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
