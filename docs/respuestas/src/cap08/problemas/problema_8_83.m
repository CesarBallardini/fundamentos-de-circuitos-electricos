function problema_8_83()
  % Problema 8.83 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): ecuación con un diodo túnel.
  imprimir({'ecuación', '$LC\frac{d^2v}{dt^2} + RC\frac{dv}{dt} + L\frac{di_D}{dt} + Ri_D + v = v_s$'; ...
            'con iD = f(v)', '$LC\frac{d^2v}{dt^2} + \left(RC + Lf''(v)\right)\frac{dv}{dt} + Rf(v) + v = v_s$'});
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
