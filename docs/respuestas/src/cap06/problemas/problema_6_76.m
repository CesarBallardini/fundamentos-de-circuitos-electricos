function problema_6_76()
  % Problema 6.76 (Alexander y Sadiku, 3.ª ed., sección 6.6): diferenciador con una entrada de dos pendientes.
  % vo = -RC dvi/dt con RC = 0.5 s y pendientes de 20 V/s y -10 V/s.
  RC = 50e3 * 10e-6;   % s
  printf('vo(t) = %s V\n', tramos([0 5e-3 15e-3], [-RC * 20, -RC * -10], 'ms', 1e3));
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
