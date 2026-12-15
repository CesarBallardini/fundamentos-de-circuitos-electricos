function problema_14_62()
  % Problema 14.62 (Alexander y Sadiku, 3.ª ed., sección 14.8): salida de un pasaaltas con seguidor.
  % |Vo| = 0.12 (f/fc)/√(1 + (f/fc)²) con fc = 1 kHz, en 200 Hz, 2 kHz y 10 kHz.
  Vi = 0.12;
  fc = 1e3;
  f = [200 2e3 10e3];
  printf('Vo en 200 Hz, 2 kHz y 10 kHz = %s V\n', lista(Vi * (f / fc) ./ sqrt(1 + (f / fc).^2)));
end

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras.
  texto = strjoin(arrayfun(@(v) sprintf('%.6g', v), x, 'UniformOutput', false), ', ');
end
