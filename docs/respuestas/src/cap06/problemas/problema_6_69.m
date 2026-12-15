function problema_6_69()
  % Problema 6.69 (Alexander y Sadiku, 3.ª ed., sección 6.6): integrador con entrada escalonada.
  % Figura 6.88, RC = 4 s: en cada tramo la salida es una recta de pendiente -vi/RC.
  RC = 4;                                   % s, 4 MOhm 1 µF
  t = [0 1e-3 2e-3 4e-3 5e-3 6e-3];         % s
  vi = [20e-3 10e-3 -20e-3 -10e-3 20e-3];   % V en cada tramo
  partes = cell(1, numel(t));
  for k = 1:numel(t)
    total = 0;
    for j = 1:numel(vi)
      total = total + -1 / RC * vi(j) * min(max(t(k) - t(j), 0), t(j + 1) - t(j));
    end
    partes{k} = sprintf('%s en %s ms', numero(round(total * 1e6 * 1e9) / 1e9 + 0), numero(t(k) * 1e3));
  end
  texto = ['rectas que unen ' strjoin(partes, '; ') '; 0 después'];
  printf('vo(t) = %s µV\n', texto);
end

function s = numero(x)
  % Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico.
  s = strrep(sprintf('%.4g', x), '-', '−');
end
