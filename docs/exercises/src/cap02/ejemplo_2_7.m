function varargout = ejemplo_2_7()
  % Ejemplo 2.7 (Alexander y Sadiku, 3.a ed., seccion 2.4): LCK con una fuente dependiente (figura 2.25).
  % Planteo nodal: incognitas [vo; io], con la corriente de control io como incognita mas.
  % Respuesta del libro: io = 6 A, vo = 24 V.
  A = [1/4, -0.5;    % nodo a: vo/4 - 0.5 io = 3
       1/4, -1];     % control: io = vo/4
  b = [3; 0];
  x = A \ b;
  vo = x(1); io = x(2);
  P = [vo^2/4, vo*(-3), vo*(-0.5*io)];
  r = struct('A', A, 'b', b, 'vo', vo, 'io', io, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('io = %.4f A\nvo = %.4f V\n', io, vo);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = ejemplo_2_7();
%! assert(r.io, 6, 1e-12);
%! assert(r.vo, 24, 1e-12);
%! assert(r.sumaP, 0, 1e-9);
