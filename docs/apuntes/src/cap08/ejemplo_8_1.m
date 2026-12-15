function ejemplo_8_1()
  % Ejemplo 8.1 (Alexander y Sadiku, 3.ª ed., sección 8.2, pp. 315–316): valores iniciales y finales.
  % 12 V, 4 Ω y 0.25 H; 2 Ω con un interruptor que se abre en t = 0, en paralelo con 0.1 F.
  % Respuesta del libro: i(0+) = 2 A, v(0+) = 4 V; di/dt = 0, dv/dt = 20 V/s; i(inf) = 0, v(inf) = 12 V.
  Vs = 12;  R1 = 4;  R2 = 2;  L = 0.25;  C = 0.1;
  i0 = Vs / (R1 + R2);            % t < 0, en cd
  v0 = R2 * i0;
  dv0 = i0 / C;                   % t = 0+: la corriente del inductor entra al capacitor
  di0 = (Vs - R1 * i0 - v0) / L;  % LTK
  imprimir({'i(0+) [A]', i0; 'v(0+) [V]', v0; 'di/dt(0+) [A/s]', di0; 'dv/dt(0+) [V/s]', dv0; ...
            'i(∞) [A]', 0; 'v(∞) [V]', Vs});
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end
