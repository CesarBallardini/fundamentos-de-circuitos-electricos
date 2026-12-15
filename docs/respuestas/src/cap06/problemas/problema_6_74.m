function problema_6_74()
  % Problema 6.74 (Alexander y Sadiku, 3.ª ed., sección 6.6): diferenciador con entrada triangular.
  % Figura 6.91: vo = -RC dvi/dt, RC = 0.2 ms, pendientes de +-10 V/s.
  RC = 20e3 * 0.01e-6;                    % s
  t = [0 1 3 4];                          % s
  vi = [0 10 -10 0];                      % V
  vo = -RC * diff(vi) ./ diff(t) * 1e3;   % mV en cada tramo
  printf('vo(t) = %s mV\n', tramos(t, vo, 's', 1));
end

function s = numero(x)
  % Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico.
  s = strrep(sprintf('%.4g', x), '-', '−');
end

function s = tramos(limites, valores, unidad, escala)
  % Texto de una función constante por tramos: «20 en 0 < t < 2 ms; −20 en 2 < t < 6 ms».
  partes = cell(1, numel(valores));
  for k = 1:numel(valores)
    partes{k} = sprintf('%s en %s < t < %s %s', numero(valores(k)), numero(limites(k) * escala), ...
                        numero(limites(k + 1) * escala), unidad);
  end
  s = strjoin(partes, '; ');
end
